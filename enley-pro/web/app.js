/**
 * EnLey PRO — cliente web con seguimiento de subidas (polling de jobs).
 */
const $ = (id) => document.getElementById(id);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const POLL_MS = 900;
const MAX_POLLS = 480;

/** Rutas antiguas (#docs, #chat, #workspace) redirigen a las vistas actuales. */
const HASH_ALIASES = {
  docs: "library",
  chat: "library",
  workspace: "admin",
};

const VIEW_LABELS = {
  overview: "Resumen",
  profile: "Perfil",
  library: "Biblioteca",
  admin: "Asuntos",
  report: "Informe DOCX",
};

const DEFAULT_VIEW = "overview";

function normalizeHashView() {
  const raw = (location.hash || "")
    .replace(/^#/, "")
    .replace(/^\/+/, "")
    .trim()
    .toLowerCase();
  const mapped = HASH_ALIASES[raw] || raw;
  return mapped in VIEW_LABELS ? mapped : DEFAULT_VIEW;
}

/** @param {string} viewId */
function showView(viewId, opts = {}) {
  const { replaceHash = true } = opts;
  const v = viewId in VIEW_LABELS ? viewId : DEFAULT_VIEW;

  document.querySelectorAll(".app-view").forEach((el) => {
    const on = el.dataset.view === v;
    el.classList.toggle("is-active", on);
    el.toggleAttribute("hidden", !on);
  });

  document.querySelectorAll(".nav-item[data-view]").forEach((ni) => {
    ni.classList.toggle("is-active", ni.dataset.view === v);
  });

  document.querySelectorAll(".topbar-jump[data-view]").forEach((btn) => {
    btn.classList.toggle("is-active", btn.dataset.view === v);
  });

  const tl = $("topbarSectionTitle");
  if (tl) tl.textContent = VIEW_LABELS[v];

  if (replaceHash && `${location.hash}`.replace(/^#/, "").replace(/^\/+/, "").trim().toLowerCase() !== v) {
    history.replaceState(null, "", `#${v}`);
  }

  const mainScroll = $("mainScroll");
  if (mainScroll) mainScroll.scrollTop = 0;

  if (v === "profile") refreshProfileUiMode();
  if (v === "library") {
    refreshWorkspaceDocuments();
    refreshActiveClientBanner();
  }
  if (v === "report") syncReportEmpresaForWorkspace({ onlyIfEmpty: true });
}

function syncViewFromRoute() {
  const raw = (location.hash || "").replace(/^#/, "").replace(/^\/+/, "").trim().toLowerCase();
  const v = normalizeHashView();
  if (!raw) {
    history.replaceState(null, "", `#${v}`);
  } else if (HASH_ALIASES[raw]) {
    history.replaceState(null, "", `#${v}`);
  }
  showView(v, { replaceHash: false });
}

function headersJson() {
  const h = { "Content-Type": "application/json" };
  const sec = $("apiSecret").value.trim();
  if (sec) h["X-Enley-Secret"] = sec;
  return h;
}

function headersSecretOnly() {
  const h = {};
  const sec = $("apiSecret").value.trim();
  if (sec) h["X-Enley-Secret"] = sec;
  return h;
}

async function apiFetch(url, init = {}) {
  const r = await fetch(url, { credentials: "same-origin", ...init });
  if (r.status === 401 && !url.includes("/api/auth/login")) {
    try {
      const ct = r.headers.get("content-type") || "";
      if (ct.includes("application/json")) {
        const j = await r.clone().json();
        const msg = typeof j.detail === "string" ? j.detail : JSON.stringify(j.detail || "");
        if (msg.includes("X-Enley-Secret")) return r;
      }
    } catch (_) {
      /* ignore parse errors */
    }
    document.dispatchEvent(new CustomEvent("enley:session-expired"));
  }
  return r;
}

function initialsFromDisplayName(name) {
  const parts = (name || "").trim().split(/\s+/).filter(Boolean);
  if (!parts.length) return "?";
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
}

function applyAuthHeaderChrome(me) {
  const blk = $("hubHeaderUser");
  if (!me || !me.auth_required || !me.user) {
    blk.classList.add("hidden");
    return;
  }
  blk.classList.remove("hidden");
  const label = me.user.display_name || me.user.username || "?";
  $("hubUserName").textContent = label;
  $("hubUserAvatar").textContent = initialsFromDisplayName(label);
}

async function gateAuthAndChrome() {
  const r = await apiFetch("/api/auth/me");
  const me = await r.json().catch(() => ({}));
  applyAuthHeaderChrome(me);
  if (!me.auth_required || me.authenticated) {
    $("loginGate").classList.add("hidden");
    $("appShell").classList.remove("hidden");
    return true;
  }
  $("loginGate").classList.remove("hidden");
  $("appShell").classList.add("hidden");
  return false;
}

async function bootstrapDataAfterLogin() {
  await Promise.all([loadCatalog(), refreshWorkspaces()]);
  loadProfile();
}

function appendChat(role, text, opts = {}) {
  const box = $("chatBox");
  const div = document.createElement("div");
  div.className = `bubble ${role === "user" ? "user" : "ai"}`;
  const who = document.createElement("div");
  who.className = "who";
  who.textContent = role === "user" ? "Usted" : "Asistente";
  const body = document.createElement("div");
  body.className = "bubble-body";
  body.textContent = text;
  div.appendChild(who);
  div.appendChild(body);

  const sources = opts.sources;
  if (role === "ai" && Array.isArray(sources) && sources.length) {
    const det = document.createElement("details");
    det.className = "chat-sources";
    const sum = document.createElement("summary");
    sum.textContent = `Pasajes de sus documentos (${sources.length})`;
    det.appendChild(sum);
    const inner = document.createElement("div");
    inner.className = "chat-sources-inner";
    for (const s of sources) {
      const blk = document.createElement("div");
      blk.className = "chat-source-block";
      const titleEl = document.createElement("div");
      titleEl.className = "chat-source-title";
      titleEl.textContent = s.title || "Extracto";
      blk.appendChild(titleEl);
      const pre = document.createElement("pre");
      pre.className = "chat-source-snippet";
      pre.textContent = s.snippet || "";
      blk.appendChild(pre);
      inner.appendChild(blk);
    }
    det.appendChild(inner);
    div.appendChild(det);
  }

  box.appendChild(div);
  box.scrollTop = box.scrollHeight;
}


function chatSessionStorageKey(slug) {
  return `enley_chat_session:${slug}`;
}

function loadChatSessionForWorkspace(slug) {
  if (!slug) return "";
  const k = chatSessionStorageKey(slug);
  let v = localStorage.getItem(k);
  if (!v) {
    const legacy = localStorage.getItem("enley_chat_session_global");
    if (legacy) {
      v = legacy;
      localStorage.setItem(k, legacy);
      localStorage.removeItem("enley_chat_session_global");
    }
  }
  return v || "";
}

function saveChatSessionForWorkspace(slug, sid) {
  if (!slug || !sid) return;
  localStorage.setItem(chatSessionStorageKey(slug), sid);
}

function syncChatSessionFromWorkspace() {
  chatSessionId = loadChatSessionForWorkspace($("wsSlug").value);
}

/** Metadatos por workspace (slug): nombre para pantalla, tipo de parte, notas. Solo en este navegador. */
const CLIENTS_REGISTRY_KEY = "enley_clients_v1";

function readClientsRegistry() {
  try {
    const raw = localStorage.getItem(CLIENTS_REGISTRY_KEY);
    const o = raw ? JSON.parse(raw) : {};
    return o && typeof o === "object" && !Array.isArray(o) ? o : {};
  } catch (_) {
    return {};
  }
}

function writeClientsRegistry(reg) {
  try {
    localStorage.setItem(CLIENTS_REGISTRY_KEY, JSON.stringify(reg));
  } catch (_) {
    /* ignore quota */
  }
}

/** @param {{ slug?: string, name?: string }[]} workspaces */
function reconcileClientsRegistry(workspaces) {
  const reg = readClientsRegistry();
  const slugs = new Set((workspaces || []).map((w) => w.slug).filter(Boolean));
  for (const w of workspaces || []) {
    const slug = w.slug;
    if (!slug) continue;
    const apiName = (w.name || "").trim();
    if (!reg[slug]) {
      reg[slug] = { displayName: apiName || slug, entityType: "", notes: "" };
    } else {
      const cur = reg[slug];
      if (!String(cur.displayName || "").trim() && apiName) cur.displayName = apiName;
    }
  }
  for (const key of Object.keys(reg)) {
    if (!slugs.has(key)) delete reg[key];
  }
  writeClientsRegistry(reg);
}

function upsertClientRecord(slug, patch) {
  if (!slug) return;
  const reg = readClientsRegistry();
  const prev = reg[slug] || { displayName: slug, entityType: "", notes: "" };
  reg[slug] = {
    displayName: String(patch.displayName ?? prev.displayName).trim() || prev.displayName,
    entityType: String(patch.entityType ?? prev.entityType ?? "").trim(),
    notes: String(patch.notes ?? prev.notes ?? ""),
  };
  writeClientsRegistry(reg);
}

function formatEntityTypeLabel(code) {
  if (code === "individual") return "Persona física";
  if (code === "corporation") return "Corporación";
  if (code === "other") return "Otro";
  return "";
}

function buildWorkspaceOptionLabel(slug, apiName, row) {
  const dn = (row?.displayName || "").trim() || (apiName || "").trim() || slug;
  const etl = formatEntityTypeLabel(row?.entityType || "");
  return etl ? `${dn} · ${etl} (${slug})` : `${dn} (${slug})`;
}

function getActiveClientLegalName() {
  const slug = ($("wsSlug")?.value || "").trim();
  if (!slug) return "";
  const reg = readClientsRegistry();
  const row = reg[slug];
  const opt = $("wsSlug")?.selectedOptions?.[0];
  const apiName = (opt?.dataset?.apiName || "").trim();
  return (row?.displayName || apiName || slug).trim();
}

function refreshActiveClientBanner() {
  const el = $("activeClientBanner");
  if (!el) return;
  const slug = ($("wsSlug")?.value || "").trim();
  const label = getActiveClientLegalName();
  const row = slug ? readClientsRegistry()[slug] : null;
  const typeLbl = formatEntityTypeLabel(row?.entityType || "");

  el.replaceChildren();
  if (!slug || !label) {
    el.classList.add("is-placeholder");
    el.appendChild(
      document.createTextNode(
        "Seleccione un asunto en la sección Asuntos: cada uno tiene su propia biblioteca de documentos."
      )
    );
    return;
  }
  el.classList.remove("is-placeholder");
  el.appendChild(document.createTextNode("Asunto activo: "));
  const strong = document.createElement("strong");
  strong.textContent = label;
  el.appendChild(strong);
  if (typeLbl) el.appendChild(document.createTextNode(` · ${typeLbl}`));
}

function loadClientMetaIntoAdminForm() {
  const slug = ($("wsSlug")?.value || "").trim();
  const dn = $("clientMetaDisplayName");
  const et = $("clientMetaEntityType");
  const nt = $("clientMetaNotes");
  if (!dn) return;
  if (!slug) {
    dn.value = "";
    if (et) et.value = "";
    if (nt) nt.value = "";
    return;
  }
  const row = readClientsRegistry()[slug];
  const opt = $("wsSlug")?.selectedOptions?.[0];
  const apiName = (opt?.dataset?.apiName || "").trim();
  dn.value = (row?.displayName || apiName || "").trim();
  if (et) et.value = row?.entityType || "";
  if (nt) nt.value = row?.notes || "";
}

function saveClientMeta() {
  const slug = ($("wsSlug")?.value || "").trim();
  if (!slug) return alert("Seleccione un asunto en la lista.");
  const dn = ($("clientMetaDisplayName")?.value || "").trim();
  const et = ($("clientMetaEntityType")?.value || "").trim();
  const notes = ($("clientMetaNotes")?.value || "").trim();
  if (!dn) return alert("Indique el nombre que verá en informes y en esta aplicación.");
  upsertClientRecord(slug, { displayName: dn, entityType: et, notes });
  void refreshWorkspaces().then(() => {
    refreshActiveClientBanner();
    syncReportEmpresaForWorkspace();
  });
}

function startNewChatSession() {
  const slug = $("wsSlug").value;
  chatSessionId = "";
  if (slug) localStorage.removeItem(chatSessionStorageKey(slug));
  const box = $("chatBox");
  if (box) box.innerHTML = "";
}

const PROFILE_STORAGE_KEY = "enley_profile_v1";

const PROFILE_ROLE_LABELS = {
  owner: "Socio / directivo",
  cpa: "Abogado(a) — litigio o asesoría",
  staff: "Personal jurídico / paralegal",
  admin: "Administrador de oficina",
  other: "Otro",
};

/** @returns {Record<string, unknown>|null} */
function readProfileObject() {
  try {
    const raw = localStorage.getItem(PROFILE_STORAGE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch (_) {
    return null;
  }
}

function isProfileCommitted() {
  const o = readProfileObject();
  if (!o || typeof o !== "object") return false;
  return !!(String(o.displayName || "").trim() && String(o.business || "").trim());
}

function formatRoleLabel(code) {
  if (!code) return "—";
  return PROFILE_ROLE_LABELS[code] || String(code);
}

let profileEditMode = false;

function fillSummaryFromStorage() {
  const o = readProfileObject();
  const setDd = (id, val) => {
    const el = $(id);
    if (!el) return;
    const s = val != null ? String(val).trim() : "";
    el.textContent = s || "—";
  };
  if (!o || typeof o !== "object") return;
  setDd("profSumName", o.displayName);
  setDd("profSumBusiness", o.business);
  setDd("profSumFirm", o.firmName);
  const roleEl = $("profSumRole");
  if (roleEl) roleEl.textContent = formatRoleLabel(o.role);
  setDd("profSumEmail", o.email);
  setDd("profSumPhone", o.phone);
  setDd("profSumNotes", o.notes);
}

function refreshProfileUiMode() {
  const lead = $("profilePageLead");
  const sum = $("profileSummaryPane");
  const editSection = $("sec-profile");
  const btnCancel = $("btnCancelProfileEdit");
  const committed = isProfileCommitted();
  const editing = committed && profileEditMode;

  if (!committed) {
    if (lead)
      lead.textContent =
        "Datos de la firma y del responsable (solo en este navegador). Los asuntos y sus bibliotecas se gestionan en Asuntos.";
    sum?.classList.add("hidden");
    editSection?.classList.remove("hidden");
    btnCancel?.classList.add("hidden");
    return;
  }

  if (lead)
    lead.textContent =
      "Perfil guardado en este equipo. Use «Editar perfil» solo cuando necesite cambiar los datos.";
  fillSummaryFromStorage();

  if (editing) {
    sum?.classList.add("hidden");
    editSection?.classList.remove("hidden");
    btnCancel?.classList.remove("hidden");
  } else {
    sum?.classList.remove("hidden");
    editSection?.classList.add("hidden");
    btnCancel?.classList.add("hidden");
  }
}

function loadProfile() {
  try {
    const raw = localStorage.getItem(PROFILE_STORAGE_KEY);
    if (!raw) {
      refreshProfileUiMode();
      return;
    }
    const o = JSON.parse(raw);
    if (typeof o.displayName === "string") $("profDisplayName").value = o.displayName;
    if (typeof o.business === "string") $("profBusiness").value = o.business;
    if (typeof o.firmName === "string" && $("profFirmName")) $("profFirmName").value = o.firmName;
    if (typeof o.role === "string") $("profRole").value = o.role;
    if (typeof o.email === "string") $("profEmail").value = o.email;
    if (typeof o.phone === "string") $("profPhone").value = o.phone;
    if (typeof o.notes === "string") $("profNotes").value = o.notes;
  } catch (_) {
    /* ignore */
  }
  refreshProfileUiMode();
  syncReportEmpresaForWorkspace({ onlyIfEmpty: true });
}

function saveProfile() {
  const data = {
    displayName: $("profDisplayName").value.trim(),
    business: $("profBusiness").value.trim(),
    firmName: ($("profFirmName")?.value || "").trim(),
    role: $("profRole").value,
    email: $("profEmail").value.trim(),
    phone: $("profPhone").value.trim(),
    notes: $("profNotes").value.trim(),
  };
  localStorage.setItem(PROFILE_STORAGE_KEY, JSON.stringify(data));
  profileEditMode = false;
  refreshProfileUiMode();
  const clientNm = getActiveClientLegalName();
  if (clientNm) $("repEmpresa").value = clientNm;
  else if (data.firmName) $("repEmpresa").value = data.firmName;
  else if (data.business) $("repEmpresa").value = data.business;
  const hint = $("profileSavedHint");
  hint.classList.remove("hidden");
  window.clearTimeout(saveProfile._t);
  saveProfile._t = window.setTimeout(() => hint.classList.add("hidden"), 3200);
}

function applyProfileBusinessToReport() {
  const fromStore = readProfileObject();
  const firm =
    (fromStore && typeof fromStore.firmName === "string" ? fromStore.firmName : "").trim() ||
    ($("profFirmName")?.value || "").trim();
  const biz =
    (fromStore && typeof fromStore.business === "string" ? fromStore.business : "").trim() ||
    $("profBusiness").value.trim();
  const b = firm || biz;
  if (!b) return alert("Indique el nombre de la firma de abogados o la empresa en el perfil primero.");
  $("repEmpresa").value = b;
}

/** Prioridad: asunto activo → firma en perfil → empresa en perfil. */
function syncReportEmpresaForWorkspace(opts = {}) {
  const onlyIfEmpty = Boolean(opts.onlyIfEmpty);
  const rep = $("repEmpresa");
  if (!rep) return;
  const clientNm = getActiveClientLegalName();
  const o = readProfileObject();
  const firm = o && typeof o.firmName === "string" ? o.firmName.trim() : "";
  const biz = o && typeof o.business === "string" ? o.business.trim() : "";
  const val = clientNm || firm || biz;
  if (!val) return;
  if (onlyIfEmpty && rep.value.trim()) return;
  rep.value = val;
}

async function loadCatalog() {
  const r = await apiFetch("/api/catalog");
  const data = await r.json();
  const sel = $("repType");
  sel.innerHTML = "";
  for (const row of data.reports || []) {
    const op = document.createElement("option");
    op.value = row.key;
    const grp =
      row.group === "pr"
        ? "PR — Hacienda"
        : row.group === "legal_pr"
          ? "PR — Práctica legal"
          : "General";
    op.textContent = `${grp}: ${row.label}`;
    sel.appendChild(op);
  }
}

async function refreshWorkspaces() {
  const r = await apiFetch("/api/workspaces", { headers: headersSecretOnly() });
  const data = await r.json();
  const list = data.workspaces || [];
  reconcileClientsRegistry(list);
  const reg = readClientsRegistry();
  const sel = $("wsSlug");
  const prev = sel.value;
  sel.innerHTML = "";
  for (const w of list) {
    const slug = w.slug;
    if (!slug) continue;
    const op = document.createElement("option");
    op.value = slug;
    op.dataset.apiName = (w.name || "").trim();
    op.textContent = buildWorkspaceOptionLabel(slug, w.name || "", reg[slug]);
    sel.appendChild(op);
  }
  if (prev && [...sel.options].some((o) => o.value === prev)) sel.value = prev;
  syncChatSessionFromWorkspace();
  refreshWorkspaceDocuments();
  loadClientMetaIntoAdminForm();
  refreshActiveClientBanner();
}

async function refreshWorkspaceDocuments() {
  const slug = $("wsSlug")?.value;
  const ul = $("workspaceDocList");
  const emptyEl = $("workspaceDocEmpty");
  const statusEl = $("workspaceDocStatus");
  if (!ul || !emptyEl) return;

  if (!slug) {
    ul.innerHTML = "";
    emptyEl.classList.remove("hidden");
    if (statusEl) statusEl.textContent = "";
    return;
  }

  if (statusEl) statusEl.textContent = "Cargando lista…";

  try {
    const r = await apiFetch(`/api/workspace/${encodeURIComponent(slug)}`, {
      headers: headersSecretOnly(),
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) {
      ul.innerHTML = "";
      emptyEl.classList.remove("hidden");
      const detail =
        typeof data.detail === "string" ? data.detail : JSON.stringify(data.detail || data);
      if (statusEl) statusEl.textContent = `No se pudo leer la biblioteca del asunto: ${detail}`;
      return;
    }

    const rows = documentsFromWorkspacePayload(data);
    ul.innerHTML = "";
    if (statusEl) statusEl.textContent = rows.length ? `${rows.length} documento(s).` : "";

    if (!rows.length) {
      emptyEl.classList.remove("hidden");
      return;
    }

    emptyEl.classList.add("hidden");
    for (const { title, path } of rows) {
      const li = document.createElement("li");
      li.className = "workspace-doc-item";
      const nameEl = document.createElement("div");
      nameEl.className = "workspace-doc-name";
      nameEl.textContent = title;
      li.appendChild(nameEl);
      if (path && path !== title) {
        const pathEl = document.createElement("div");
        pathEl.className = "workspace-doc-path";
        pathEl.textContent = path;
        li.appendChild(pathEl);
      }
      ul.appendChild(li);
    }
  } catch (e) {
    ul.innerHTML = "";
    emptyEl.classList.remove("hidden");
    if (statusEl) statusEl.textContent = String(e.message || e);
  }
}

/** @returns {{ title: string, path: string }[]} */
function documentsFromWorkspacePayload(data) {
  const ws = workspaceRootFromApiPayload(data);
  if (!ws) return [];
  const docs = ws.documents;
  if (!Array.isArray(docs)) return [];
  const out = [];
  for (const d of docs) {
    if (typeof d === "string") {
      const p = d.trim();
      if (p) out.push({ title: p.split("/").pop() || p, path: p });
      continue;
    }
    if (!d || typeof d !== "object") continue;
    const path = String(d.docpath || d.path || d.location || d.name || "").trim();
    const title = String(d.title || d.name || (path ? path.split("/").pop() : "") || "Documento").trim();
    if (title || path) out.push({ title: title || path, path: path || title });
  }
  return out;
}

function workspaceRootFromApiPayload(data) {
  if (!data || typeof data !== "object") return null;
  let ws = data.workspace;
  if (Array.isArray(ws)) ws = ws[0];
  return ws && typeof ws === "object" ? ws : null;
}

async function ensureWorkspace() {
  const name = $("wsName").value.trim();
  if (!name)
    return alert("Indique el nombre legal o razón social de la parte o expediente para crear su biblioteca.");
  const ent = ($("wsEntityType")?.value || "").trim();
  const r = await apiFetch("/api/workspaces/ensure", {
    method: "POST",
    headers: headersJson(),
    body: JSON.stringify({ name }),
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    $("healthOut").textContent = JSON.stringify(data, null, 2);
    return;
  }
  $("healthOut").textContent = JSON.stringify(data, null, 2);
  await refreshWorkspaces();
  const slug = data.slug;
  if (slug) {
    $("wsSlug").value = slug;
    upsertClientRecord(slug, { displayName: name, entityType: ent });
    await refreshWorkspaces();
    $("wsSlug").value = slug;
    syncReportEmpresaForWorkspace();
    $("wsName").value = "";
  }
}

/** Hub-style pipeline: recepción → procesamiento → biblioteca (sin porcentajes ficticios). */
function syncUploadPipeline({ phase }) {
  const steps = [...document.querySelectorAll("#uploadPipeline .upload-pipeline-step")];
  const warn = phase === "warning";
  steps.forEach((el, i) => {
    el.classList.remove("is-done", "is-current", "is-pending", "is-warn");
    if (phase === "fail") {
      el.classList.toggle("is-warn", i === 0);
      el.classList.toggle("is-current", i === 0);
      el.classList.toggle("is-pending", i > 0);
    } else if (phase === "transfer") {
      el.classList.toggle("is-current", i === 0);
      el.classList.toggle("is-pending", i > 0);
    } else if (phase === "process") {
      el.classList.toggle("is-done", i === 0);
      el.classList.toggle("is-current", i === 1);
      el.classList.toggle("is-pending", i === 2);
    } else if (phase === "ok" || phase === "warning") {
      el.classList.toggle("is-done", i < 2);
      el.classList.toggle("is-current", i === 2);
      if (i === 2 && warn) el.classList.add("is-warn");
    }
  });
  $("uploadProgressWrap").setAttribute(
    "aria-busy",
    phase === "transfer" || phase === "process" ? "true" : "false"
  );
}

function terminalJobCount(jobs) {
  return jobs.filter((j) => j.row && (j.row.status === "done" || j.row.status === "error")).length;
}

/**
 * @param {"transfer"|"process"|"ok"|"warning"} phase
 * @param {{ id: string, name: string, row: object }[]} jobs
 * @param {{ caption?: string, meta?: string }} extra
 */
function setUploadActivityUI(phase, jobs, extra = {}) {
  const captionEl = $("uploadActivityCaption");
  const metaEl = $("uploadProgressMeta");
  const track = $("uploadProgressTrack");
  const fill = $("uploadProgressFill");
  const ind = $("uploadProgressIndeterminate");

  const n = jobs.length || 1;
  let pct = 0;
  let showIndeterminate = false;

  if (phase === "transfer") {
    pct = 0;
    showIndeterminate = true;
    captionEl.textContent =
      extra.caption || "Transfiriendo los archivos de forma segura hacia el servidor EnLey.";
    metaEl.textContent =
      extra.meta ||
      (jobs.length ? `${jobs.length} documento(s) en este envío.` : "Documentos listos para enviar.");
  } else if (phase === "process") {
    const done = jobs.filter((j) => j.row?.status === "done").length;
    const err = jobs.filter((j) => j.row?.status === "error").length;
    const inflight = jobs.filter((j) => {
      const s = j.row?.status;
      return s === "queued" || s === "uploading";
    }).length;
    pct = Math.round((terminalJobCount(jobs) / n) * 100);
    showIndeterminate = jobs.some((j) => j.row?.status === "uploading");

    captionEl.textContent =
      extra.caption ||
      (jobs.some((j) => j.row?.status === "uploading")
        ? "Procesando e incorporando contenido a la biblioteca del asunto."
        : "Los documentos están en cola en el servidor; en breve pasan a procesamiento.");

    const parts = [`${n} en este lote`];
    if (done) parts.push(`${done} incorporado(s)`);
    if (inflight) parts.push(`${inflight} en curso`);
    if (err) parts.push(`${err} con incidencia`);
    metaEl.textContent = extra.meta || parts.join(" · ");
  } else {
    pct = 100;
    showIndeterminate = false;
    captionEl.textContent =
      extra.caption ||
      (phase === "warning"
        ? "Proceso cerrado; revise los elementos marcados abajo y el detalle técnico si lo necesita."
        : "Todos los documentos completaron el flujo según la respuesta del servidor.");
    metaEl.textContent = extra.meta || "Puede continuar con consultas al asistente o la generación del informe.";
  }

  syncUploadPipeline({ phase });

  fill.style.width = `${pct}%`;
  track.setAttribute("aria-valuenow", String(pct));
  ind.classList.toggle("hidden", !showIndeterminate);
}

function renderUploadJobs(jobs) {
  const ul = $("uploadJobList");
  ul.innerHTML = "";
  for (const j of jobs) {
    const row = j.row || {};
    const st = row.status || "queued";
    const li = document.createElement("li");
    const dot = document.createElement("span");
    dot.className = `job-dot ${st}`;
    dot.setAttribute("aria-hidden", "true");
    const body = document.createElement("div");
    body.className = "job-body";
    const nm = document.createElement("div");
    nm.className = "job-name";
    nm.textContent = j.name;
    const msg = document.createElement("div");
    msg.className = "job-msg";
    msg.textContent = row.message || "En espera…";
    body.appendChild(nm);
    body.appendChild(msg);
    li.appendChild(dot);
    li.appendChild(body);
    ul.appendChild(li);
  }
}

async function pollUploadJob(jobId) {
  const r = await apiFetch(`/api/upload-jobs/${encodeURIComponent(jobId)}`, {
    headers: headersSecretOnly(),
  });
  if (!r.ok) {
    const t = await r.text();
    throw new Error(t || `HTTP ${r.status}`);
  }
  return r.json();
}

function showToast(kind, text) {
  const el = $("uploadToast");
  el.className = `toast ${kind}`;
  el.textContent = text;
  el.classList.remove("hidden");
}

function hideToast() {
  $("uploadToast").classList.add("hidden");
}

async function uploadFiles(fileList) {
  const slug = $("wsSlug").value;
  if (!slug) return alert("Seleccione un asunto activo en Asuntos antes de subir archivos.");

  const list = Array.from(fileList).filter((f) => f.size > 0);
  if (!list.length) return alert("No hay archivos con contenido para subir.");

  hideToast();
  $("uploadOut").textContent = "";
  $("uploadIdlePane").classList.add("hidden");
  $("uploadProgressWrap").classList.remove("hidden");
  $("dropZone").classList.add("uploading");

  const fd = new FormData();
  for (const f of list) fd.append("files", f);

  try {
    const placeholderJobs = list.map((f) => ({
      id: "",
      name: f.name,
      row: { status: "pending", message: "—" },
    }));
    setUploadActivityUI("transfer", placeholderJobs, {
      meta: `${list.length} documento(s) en este lote.`,
    });

    const r = await apiFetch(`/api/workspace/${encodeURIComponent(slug)}/upload-async`, {
      method: "POST",
      headers: headersSecretOnly(),
      body: fd,
    });
    const txt = await r.text();
    let data;
    try {
      data = JSON.parse(txt);
    } catch {
      throw new Error(txt || "Respuesta inválida del servidor");
    }
    if (!r.ok) {
      throw new Error(data.detail || JSON.stringify(data));
    }

    const ids = data.job_ids || [];
    if (!ids.length) throw new Error("El servidor no devolvió trabajos de subida.");

    const jobs = ids.map((id, i) => ({
      id,
      name: list[i]?.name || `Archivo ${i + 1}`,
      row: { status: "queued", message: "En cola…" },
    }));

    let polls = 0;
    let timedOut = false;
    while (polls < MAX_POLLS) {
      const rows = await Promise.all(
        jobs.map(async (j) => {
          try {
            return await pollUploadJob(j.id);
          } catch (e) {
            return {
              status: "error",
              message: "No se pudo leer el estado del trabajo",
              detail: String(e.message || e),
            };
          }
        })
      );
      jobs.forEach((j, i) => {
        j.row = rows[i];
      });

      renderUploadJobs(jobs);
      const done = jobs.every((j) => j.row.status === "done" || j.row.status === "error");
      const anyErr = jobs.some((j) => j.row.status === "error");
      const extra = {};
      if (anyErr && !done) {
        extra.caption =
          "Hay incidencias en uno o más archivos; el resto puede seguir procesándose en segundo plano.";
      }
      setUploadActivityUI("process", jobs, extra);

      if (done) break;
      polls += 1;
      await sleep(POLL_MS);
    }

    if (polls >= MAX_POLLS) {
      timedOut = true;
      try {
        const rows = await Promise.all(
          jobs.map(async (j) => {
            try {
              return await pollUploadJob(j.id);
            } catch (e) {
              return { status: "error", message: String(e.message || e) };
            }
          })
        );
        jobs.forEach((j, i) => {
          j.row = rows[i];
        });
      } catch (_) {}
      renderUploadJobs(jobs);
      setUploadActivityUI("warning", jobs, {
        caption:
          "Tiempo de espera prolongado en esta ventana; el servidor puede seguir trabajando. Consulte el panel de administración o reintente más tarde.",
        meta: `Último estado conocido: ${terminalJobCount(jobs)} de ${jobs.length} trabajo(s) cerrado(s).`,
      });
    }

    const uploads = jobs.map((j) => {
      const lr = j.row.last_result;
      if (lr && typeof lr === "object") return lr;
      return {
        job_id: j.id,
        file_name: j.name,
        status: j.row.status,
        message: j.row.message,
        detail: j.row.detail,
      };
    });
    $("uploadOut").textContent = JSON.stringify({ uploads, timed_out: timedOut }, null, 2);

    const anyErr = jobs.some((j) => j.row.status === "error");
    const badEmbed = uploads.some((u) => u && u.workspace_embed_verified === false);

    if (!timedOut) {
      setUploadActivityUI(anyErr || badEmbed ? "warning" : "ok", jobs, {
        caption: badEmbed
          ? "Archivos recibidos; confirme con quien administra el sistema que aparecen en la biblioteca del asunto y que el procesamiento documental está activo."
          : undefined,
      });
    }

    if (timedOut) {
      showToast("warn", "La operación sigue en curso en el servidor. Consulte el detalle técnico o al administrador.");
    } else if (anyErr) {
      showToast("err", "Algunos archivos no se procesaron correctamente. Revise el listado y el detalle técnico.");
    } else if (badEmbed) {
      showToast(
        "warn",
        "Archivos recibidos; verifique en la biblioteca del asunto que los archivos figuren listos para consultas."
      );
    } else {
      showToast("ok", "Documentos enviados e incorporados según la respuesta del servidor.");
    }
    refreshWorkspaceDocuments();
  } catch (e) {
    console.error(e);
    showToast("err", e.message || String(e));
    $("uploadActivityCaption").textContent = "No se pudo completar el envío.";
    $("uploadProgressMeta").textContent = e.message || String(e);
    $("uploadProgressFill").style.width = "0%";
    $("uploadProgressTrack").setAttribute("aria-valuenow", "0");
    $("uploadProgressIndeterminate").classList.add("hidden");
    syncUploadPipeline({ phase: "fail" });
  } finally {
    $("dropZone").classList.remove("uploading");
    $("uploadProgressIndeterminate").classList.add("hidden");
    $("fileInput").value = "";
  }
}

async function sendChat() {
  const slug = $("wsSlug").value;
  const msg = $("chatMsg").value.trim();
  if (!slug || !msg) return;
  appendChat("user", msg);
  $("chatMsg").value = "";
  const modeEl = $("chatModePref");
  const modeVal = modeEl && modeEl.value ? modeEl.value : undefined;
  const body = { message: msg, session_id: chatSessionId || undefined };
  if (modeVal) body.mode = modeVal;
  const r = await apiFetch(`/api/workspace/${encodeURIComponent(slug)}/chat`, {
    method: "POST",
    headers: headersJson(),
    body: JSON.stringify(body),
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    appendChat("ai", "Error: " + (data.detail || r.status));
    return;
  }
  chatSessionId = data.session_id || chatSessionId;
  saveChatSessionForWorkspace(slug, chatSessionId);
  appendChat("ai", data.reply || "(vacío)", { sources: data.sources });
}

async function downloadReport() {
  const slug = $("wsSlug").value;
  const empresa = $("repEmpresa").value.trim();
  const period = $("repPeriod").value.trim();
  const report_type = $("repType").value;
  if (!slug || !empresa)
    return alert("Seleccione el asunto activo y el titular del informe; por defecto se usa el nombre del asunto seleccionado.");

  const REPORT_JOB_POLL_MS = 900;
  const REPORT_JOB_MAX_MS = 54 * 60 * 1000;

  $("reportOut").textContent = "";
  const btn = $("btnReport");
  const prevDisabled = btn.disabled;
  btn.disabled = true;

  $("reportProgress").classList.remove("hidden");
  resetReportProgressUi();
  setReportProgressUi({
    pct: 5,
    phase: "Encolando generación del informe…",
    detail: "",
    pulse: true,
    busy: true,
    isError: false,
  });

  const started = Date.now();
  const tick = window.setInterval(() => {
    const el = $("reportProgressElapsed");
    if (el) el.textContent = formatReportElapsed(Date.now() - started);
  }, 400);

  let deferHideMs = 0;
  try {
    const startR = await apiFetch(`/api/workspace/${encodeURIComponent(slug)}/report-async`, {
      method: "POST",
      headers: headersJson(),
      body: JSON.stringify({ empresa, period, report_type }),
    });
    const startData = await startR.json().catch(() => ({}));
    if (!startR.ok) {
      const detail =
        typeof startData.detail === "string"
          ? startData.detail
          : JSON.stringify(startData.detail || startData, null, 2);
      $("reportOut").textContent = detail;
      setReportProgressUi({
        pct: 0,
        phase: "No se pudo iniciar la generación.",
        detail,
        pulse: false,
        busy: false,
        isError: true,
      });
      return;
    }

    const job_id = startData.job_id;
    if (!job_id) {
      $("reportOut").textContent = "Respuesta inválida del servidor (sin job_id).";
      setReportProgressUi({
        pct: 0,
        phase: "Error al iniciar.",
        detail: "Respuesta inválida del servidor (sin job_id).",
        pulse: false,
        busy: false,
        isError: true,
      });
      return;
    }

    const deadline = Date.now() + REPORT_JOB_MAX_MS;
    let pollFirst = true;
    while (Date.now() < deadline) {
      if (!pollFirst) await sleep(REPORT_JOB_POLL_MS);
      pollFirst = false;
      const pr = await apiFetch(`/api/report-jobs/${encodeURIComponent(job_id)}`, {
        headers: headersSecretOnly(),
      });
      const row = await pr.json().catch(() => ({}));
      if (!pr.ok) {
        const detail =
          typeof row.detail === "string"
            ? row.detail
            : JSON.stringify(row.detail || row, null, 2);
        $("reportOut").textContent = detail;
        setReportProgressUi({
          pct: 0,
          phase: "No se pudo consultar el estado del informe.",
          detail,
          pulse: false,
          busy: false,
          isError: true,
        });
        return;
      }

      const pct = typeof row.progress_pct === "number" ? row.progress_pct : 0;
      const st = row.status || "";
      const pulse = st === "queued" || st === "llm";
      setReportProgressUi({
        pct,
        phase: row.message || "En proceso…",
        detail: row.detail || "",
        pulse,
        busy: true,
        isError: false,
      });

      if (st === "error") {
        const errText = [row.detail, row.message].filter(Boolean).join("\n") || "Error al generar el informe";
        $("reportOut").textContent = errText;
        setReportProgressUi({
          pct: 0,
          phase: row.message || "Error",
          detail: row.detail || "",
          pulse: false,
          busy: false,
          isError: true,
        });
        return;
      }

      if (row.ready_for_download) {
        setReportProgressUi({
          pct: 100,
          phase: "Descargando archivo Word…",
          detail: "",
          pulse: false,
          busy: true,
          isError: false,
        });
        const dr = await apiFetch(`/api/report-jobs/${encodeURIComponent(job_id)}/download`, {
          headers: headersSecretOnly(),
        });
        if (!dr.ok) {
          const err = await dr.json().catch(() => ({ detail: dr.statusText }));
          const detail =
            typeof err.detail === "string" ? err.detail : JSON.stringify(err.detail || err, null, 2);
          $("reportOut").textContent = detail;
          setReportProgressUi({
            pct: 100,
            phase: "No se pudo descargar el archivo.",
            detail,
            pulse: false,
            busy: false,
            isError: true,
          });
          return;
        }
        const blob = await dr.blob();
        const cd = dr.headers.get("Content-Disposition") || "";
        let fname = "Enley_report.docx";
        const m = /filename="([^"]+)"/.exec(cd);
        if (m) fname = m[1];
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = fname;
        a.click();
        URL.revokeObjectURL(url);
        $("reportOut").textContent = `Descarga iniciada: ${fname}`;
        setReportProgressUi({
          pct: 100,
          phase: "Descarga iniciada.",
          detail: fname,
          pulse: false,
          busy: false,
          isError: false,
        });
        deferHideMs = 2800;
        return;
      }
    }

    $("reportOut").textContent =
      "Tiempo de espera en esta ventana. El servidor puede seguir procesando; consulte al administrador o pulse de nuevo «Descargar DOCX» tras unos minutos.";
    setReportProgressUi({
      pct: 0,
      phase: "Tiempo de espera agotado en el navegador.",
      detail:
        "Si el servidor sigue elaborando el informe, puede obtener el archivo en un reintento; revise también los logs si dispone de ellos.",
      pulse: false,
      busy: false,
      isError: true,
    });
  } finally {
    window.clearInterval(tick);
    btn.disabled = prevDisabled;
    window.setTimeout(() => {
      $("reportProgress").classList.add("hidden");
      resetReportProgressUi();
    }, deferHideMs);
  }
}

function formatReportElapsed(ms) {
  const s = Math.floor(ms / 1000);
  const m = Math.floor(s / 60);
  const r = s % 60;
  return `${String(m).padStart(2, "0")}:${String(r).padStart(2, "0")}`;
}

/** @param {{ pct?: number, phase?: string, detail?: string, pulse?: boolean, busy?: boolean, isError?: boolean }} opts */
function setReportProgressUi(opts) {
  const {
    pct = 0,
    phase = "",
    detail = "",
    pulse = false,
    busy = true,
    isError = false,
  } = opts;
  const wrap = $("reportProgress");
  if (wrap) wrap.setAttribute("aria-busy", busy ? "true" : "false");
  const phaseEl = $("reportProgressPhase");
  if (phaseEl && phase) phaseEl.textContent = phase;
  const det = $("reportProgressDetail");
  if (det) {
    det.textContent = detail || "";
    det.classList.toggle("hidden", !detail);
    det.classList.toggle("is-error", Boolean(isError && detail));
  }
  const fill = $("reportProgressFill");
  const track = $("reportProgressTrack");
  if (fill && track) {
    fill.classList.toggle("progress-fill-pulse", pulse);
    if (!pulse) {
      const w = Math.min(100, Math.max(0, pct));
      fill.style.width = `${w}%`;
      track.setAttribute("aria-valuenow", String(Math.round(w)));
    } else {
      fill.style.width = "";
      track.setAttribute("aria-valuenow", "0");
    }
  }
}

function resetReportProgressUi() {
  const fill = $("reportProgressFill");
  const track = $("reportProgressTrack");
  if (fill) {
    fill.classList.add("progress-fill-pulse");
    fill.style.width = "";
  }
  if (track) track.setAttribute("aria-valuenow", "0");
  const el = $("reportProgressElapsed");
  if (el) el.textContent = "00:00";
  const phaseEl = $("reportProgressPhase");
  if (phaseEl) phaseEl.textContent = "";
  const det = $("reportProgressDetail");
  if (det) {
    det.textContent = "";
    det.classList.add("hidden");
    det.classList.remove("is-error");
  }
  $("reportProgress")?.setAttribute("aria-busy", "false");
}

async function main() {
  initAppChrome();

  $("btnEnsure").onclick = ensureWorkspace;
  $("btnRefreshWs").onclick = refreshWorkspaces;
  $("btnSaveClientMeta")?.addEventListener("click", saveClientMeta);
  $("btnRefreshDocs").onclick = () => refreshWorkspaceDocuments();
  $("wsSlug").addEventListener("change", () => {
    syncChatSessionFromWorkspace();
    refreshWorkspaceDocuments();
    loadClientMetaIntoAdminForm();
    refreshActiveClientBanner();
    syncReportEmpresaForWorkspace();
  });
  $("btnChat").onclick = sendChat;
  $("btnChatReset").onclick = startNewChatSession;
  $("btnReport").onclick = downloadReport;
  $("chatMsg").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendChat();
    }
  });

  $("btnHealth").onclick = async () => {
    const r = await apiFetch("/api/health");
    $("healthOut").textContent = JSON.stringify(await r.json(), null, 2);
    showView("admin");
  };

  document.addEventListener("enley:session-expired", () => {
    $("loginGate").classList.remove("hidden");
    $("appShell").classList.add("hidden");
    $("loginError").textContent = "Sesión no válida o expirada. Entre de nuevo.";
    $("loginError").classList.remove("hidden");
    applyAuthHeaderChrome({ auth_required: true, authenticated: false });
  });

  $("loginForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    $("loginError").classList.add("hidden");
    const r = await apiFetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        username: $("loginUser").value.trim(),
        password: $("loginPass").value,
      }),
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) {
      $("loginError").textContent =
        typeof data.detail === "string" ? data.detail : "No se pudo iniciar sesión.";
      $("loginError").classList.remove("hidden");
      return;
    }
    const ok = await gateAuthAndChrome();
    if (ok) {
      await bootstrapDataAfterLogin();
      syncViewFromRoute();
    }
  });

  $("btnLogout").addEventListener("click", async () => {
    await apiFetch("/api/auth/logout", { method: "POST" });
    $("loginPass").value = "";
    $("loginError").classList.add("hidden");
    await gateAuthAndChrome();
  });

  const dz = $("dropZone");
  const fi = $("fileInput");
  dz.addEventListener("dragover", (e) => {
    e.preventDefault();
    dz.classList.add("drag");
  });
  dz.addEventListener("dragleave", () => dz.classList.remove("drag"));
  dz.addEventListener("drop", (e) => {
    e.preventDefault();
    dz.classList.remove("drag");
    uploadFiles(e.dataTransfer.files);
  });
  fi.addEventListener("change", () => uploadFiles(fi.files));

  $("btnSaveProfile").onclick = saveProfile;
  $("btnEditProfile").onclick = () => {
    profileEditMode = true;
    loadProfile();
    refreshProfileUiMode();
  };
  $("btnCancelProfileEdit").onclick = () => {
    profileEditMode = false;
    loadProfile();
    refreshProfileUiMode();
  };
  $("btnApplyProfileToReport").onclick = applyProfileBusinessToReport;
  $("btnApplyProfileToReportSummary").onclick = applyProfileBusinessToReport;

  const ok = await gateAuthAndChrome();
  if (ok) {
    await bootstrapDataAfterLogin();
    syncViewFromRoute();
  }

  window.addEventListener("hashchange", () => {
    const raw = (location.hash || "").replace(/^#/, "").replace(/^\/+/, "").trim().toLowerCase();
    const v = normalizeHashView();
    if (HASH_ALIASES[raw]) {
      history.replaceState(null, "", `#${v}`);
    }
    showView(v, { replaceHash: false });
  });
}

main().catch(console.error);

function initAppChrome() {
  const shell = $("appShell");
  const backdrop = $("sidebarBackdrop");
  const toggleBtn = $("btnSidebarToggle");

  function closeMobileSidebar() {
    shell?.classList.remove("sidebar-open");
  }

  toggleBtn?.addEventListener("click", () => shell?.classList.toggle("sidebar-open"));
  backdrop?.addEventListener("click", closeMobileSidebar);

  document.querySelectorAll(".topbar-jump[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => {
      showView(btn.dataset.view);
      closeMobileSidebar();
    });
  });

  document.querySelectorAll("[data-view-link]").forEach((a) => {
    a.addEventListener("click", (e) => {
      e.preventDefault();
      const v = a.getAttribute("data-view-link");
      showView(v in VIEW_LABELS ? v : DEFAULT_VIEW);
      closeMobileSidebar();
    });
  });

  document.querySelectorAll('.sidebar-nav a[href^="#"]').forEach((a) => {
    a.addEventListener("click", () => closeMobileSidebar());
  });
}
