# 🚀 EmbeddingGemma ONNX - Servidor en Contenedor

Este proyecto implementa un **servidor de embeddings basado en EmbeddingGemma (ONNX)**, empaquetado en un contenedor Docker y expuesto mediante una API REST con **FastAPI**.  

Permite generar representaciones vectoriales (*embeddings*) para texto en modo **document** o **query**, usando el modelo público:

- [onnx-community/embeddinggemma-300m-ONNX](https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX)

---

## 📦 Características

- Modelo **Gemma Embeddings** ya exportado a **ONNX** (sin necesidad de PyTorch).  
- Servicio accesible vía HTTP en `http://localhost:8000/embed`.  
- Basado en **FastAPI** (rápido y ligero).  
- Totalmente contenerizado con **Docker**.  
- Compatible con pipelines de **búsqueda semántica**, **RAG** y **similaridad de texto**.

---

## ⚙️ Instalación y uso

### 1. Clonar y ejecutar el script de setup
```bash
git clone https://github.com/metalback/embedding-gemma.git
cd embedding-gemma
docker compose up --build
````

Esto construirá la imagen `gemma-embedder` y levantará el contenedor en el puerto **8000**.

---

### 2. Probar el servicio

Ejemplo de request con `curl`:

```bash
curl -X POST http://localhost:8000/embed \
     -H "Content-Type: application/json" \
     -d '{"text":"Which planet is known as the Red Planet?", "mode":"query"}'
```

La respuesta será un vector de embeddings en formato JSON.

---

## 📂 Estructura

```
embedder/
├── app.py        # API con FastAPI y ONNX Runtime
├── Dockerfile    # Imagen del servicio
Makefile          # Script para construcción y ejecución
README.md         # Documentación del proyecto
```

---

## 👤 Contacto

* **Mauricio Beltrán**
  
* mgbeltranb@gmail.com
  
* [LinkedIn](https://www.linkedin.com/in/mauricio-beltr%C3%A1n-49794345/)

---

## 📜 Licencia

Este proyecto se distribuye bajo la licencia **GNU General Public License (GPL v3.0)**.

Eres libre de usar, modificar y redistribuir este software bajo los términos de la GPL.
Para más información, consulta el archivo [LICENSE](https://www.gnu.org/licenses/gpl-3.0.html).

