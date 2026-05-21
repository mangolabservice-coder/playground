# EnLey PRO

Homólogo de **Cuadrao PRO** orientado a **firmas de abogados**: misma tubería técnica (AnythingLLM, workspaces, subidas con jobs, informes DOCX), con **marca EnLey, copy y tema visual** para la práctica legal (asuntos / expedientes, archivo documental, avisos de responsabilidad profesional).

Cada **workspace** sigue siendo un cofre cerrado: documentos y conversaciones del asistente no se mezclan entre mandantes.

## Relación con Cuadrao PRO

- **Código**: paquete `enley_pro`, variables `ENLEY_*`, cookie `enley_session`, header `X-Enley-Secret`, datos por defecto en `~/.enley_pro`.
- **Catálogo de informes y prompts**: además del bloque tributario (**Hacienda PR** heredado de Cuadrao), hay un grupo **PR — Práctica legal** con borradores típicos ante tribunales y en transacciones comunes en Puerto Rico (**demandas, contestaciones, memoriales, cautelares, contratos**, etc.). Sustituibles ampliándose `catalog.py` / `prompts.py`.

> Los documentos generados son **borradores**. No constituyen asesoría legal automatizada; el profesional licenciado debe revisar y aprobar antes de cualquier uso ante tribunales o terceros.

## Requisitos

- Python **3.9+** (recomendado 3.11+).
- Instancia de **AnythingLLM** accesible y API key de desarrollador.

## Configuración

```bash
cd enley-pro
cp .env.example .env
# ALLM_URL, ALLM_API_KEY o ALLM_KEY
# Opcional: ENLEY_DATA_DIR y archivo allm_config.json con {"api_key":"..."} (prioridad sobre env si define api_key)
```

Opcional: define `ENLEY_API_SECRET` y en la UI introduce el mismo valor en «Secreto API» para enviar el header `X-Enley-Secret`.

## Ejecutar

```bash
pip install -r requirements.txt
python -m uvicorn enley_pro.main:app --host 127.0.0.1 --port 8765
```

Abre [http://127.0.0.1:8765](http://127.0.0.1:8765).

## Docker (stack propio, contenedores separados)

Tres servicios en la misma red — **EnLey PRO**, **AnythingLLM**, **Ollama**. AnythingLLM usa `LLM_PROVIDER=ollama` y `EMBEDDING_ENGINE=ollama` hacia `ollama:11434`, alineado con el [`.env.example` upstream](https://github.com/Mintplex-Labs/anything-llm/blob/master/docker/.env.example).

```bash
cp .env.example .env
mkdir -p docker-data/anythingllm/storage docker-data/ollama
touch docker-data/anythingllm/server.env

docker compose build
docker compose up -d

docker compose exec ollama ollama pull llama3.2
docker compose exec ollama ollama pull nomic-embed-text
```

- UI: [http://127.0.0.1:8765](http://127.0.0.1:8765)
- AnythingLLM: [http://127.0.0.1:3001](http://127.0.0.1:3001)
- Ollama: [http://127.0.0.1:11434](http://127.0.0.1:11434)

Datos persistentes en `docker-data/anythingllm/storage` y `docker-data/ollama`. La subida usa **`addToWorkspaces`** en multipart para enlazar documentos al workspace correctamente.

**Si AnythingLLM no arranca** con «mount … server.env … not a directory»: `docker-compose` monta `docker-data/anythingllm/server.env` como **archivo** en `/app/server/.env`. Si creó una carpeta por error (`mkdir server.env`), bórrela y cree un archivo: `rm -rf docker-data/anythingllm/server.env && touch docker-data/anythingllm/server.env`.

Si AnythingLLM ya corre en otro host, comenta esos servicios en `docker-compose.yml` y ajusta `ALLM_URL`.

## Flujo de uso

1. **Crear / abrir workspace** — un expediente por asunto, mandante o cuenta corporativa.
2. **Subir documentos** — AnythingLLM procesa e indexa (subida síncrona o **async** + jobs).
3. **Consulta IA** — preguntas en español (u otro idioma configurado) sobre lo indexado del asunto activo.
4. **Generar informe** — tipo de informe del catálogo, referencia de parte y período; descarga `.docx`.

## API (referencia rápida)

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/health` | Estado y si hay API key resuelta |
| GET | `/api/catalog` | Lista de tipos de informe |
| GET | `/api/workspaces` | Lista workspaces AnythingLLM |
| POST | `/api/workspaces/ensure` | Crear workspace si no existe |
| GET | `/api/workspace/{slug}` | Payload del workspace (proxy AnythingLLM) |
| POST | `/api/workspace/{slug}/recreate` | JSON `{"confirm":"RESET"}` — nuevo workspace mismo nombre (limpia vectores) |
| POST | `/api/workspace/{slug}/upload` | Multipart `files` — subida síncrona |
| POST | `/api/workspace/{slug}/upload-async` | Multipart `files` — devuelve `job_ids`; poll GET `/api/upload-jobs/{id}` |
| GET | `/api/upload-jobs/{job_id}` | Estado de subida en segundo plano |
| POST | `/api/workspace/{slug}/chat` | JSON `{ "message", "session_id?" }` |
| POST | `/api/workspace/{slug}/report` | JSON `{ "empresa", "report_type", "period?" }` → DOCX |

## Estructura

```
enley-pro/
  enley_pro/
    branding.py       # Nombre de producto / strings DOCX
    settings.py       # Pydantic-settings + resolución de API key (env + allm_config.json)
    allm_errors.py    # Parseo de errores HTTP AnythingLLM
    anythingllm.py    # Cliente urllib (workspaces, upload, chat, recreate)
    upload_jobs.py    # Jobs en thread
    prompts.py        # Plantillas de informes (+ PR, heredadas de Cuadrao)
    docx_report.py    # Markdown → Word
    catalog.py        # Catálogo API/UI
    main.py           # FastAPI + estáticos
  web/
  requirements.txt
  .env.example
  Dockerfile
  docker-compose.yml
```
