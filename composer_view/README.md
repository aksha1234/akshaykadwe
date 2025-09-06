# RAG Pipeline Composer

A visual interface for composing and managing RAG (Retrieval-Augmented Generation) pipelines. This tool allows you to create, view, edit, and delete RAG pipelines through a user-friendly interface.

## Features

- Create new RAG pipelines with multiple components
- View existing pipelines and their configurations
- Edit pipeline components and configurations
- Delete pipelines
- Validate pipeline configurations
- Support for various component types:
  - Document Loader
  - Text Splitter
  - Embeddings
  - Vector Store
  - LLM
  - Output Processor

## Prerequisites

- Python 3.8+
- FastAPI
- Streamlit
- Requests

## Installation

1. Make sure you have all the required dependencies installed:
```bash
pip install fastapi uvicorn streamlit requests
```

2. Clone the repository and navigate to the composer_view directory:
```bash
cd RAG/composer_view
```

## Usage

1. Start the FastAPI backend server:
```bash
python composer.py
```

2. In a new terminal, start the Streamlit frontend:
```bash
streamlit run frontend.py
```

3. Open your web browser and navigate to:
   - Frontend: http://localhost:8501
   - API Documentation: http://localhost:8000/docs

## Creating a Pipeline

1. Click on "Create Pipeline" in the sidebar
2. Enter a name and description for your pipeline
3. Add components by specifying:
   - Component name
   - Component type
   - Configuration (if needed)
   - Connections to other components
4. Click "Create Pipeline" to save

## Viewing Pipelines

1. Click on "View Pipelines" in the sidebar
2. Click on any pipeline name to expand and view its details
3. Use the "Validate" button to check the pipeline configuration

## Editing a Pipeline

1. Click on "Edit Pipeline" in the sidebar
2. Select the pipeline you want to edit
3. Modify the pipeline details and components
4. Click "Update Pipeline" to save changes

## Deleting a Pipeline

1. Click on "Delete Pipeline" in the sidebar
2. Select the pipeline you want to delete
3. Click "Delete Pipeline" to confirm

## API Endpoints

The backend provides the following REST API endpoints:

- `POST /pipelines/` - Create a new pipeline
- `GET /pipelines/` - List all pipelines
- `GET /pipelines/{pipeline_name}` - Get a specific pipeline
- `PUT /pipelines/{pipeline_name}` - Update a pipeline
- `DELETE /pipelines/{pipeline_name}` - Delete a pipeline
- `POST /pipelines/{pipeline_name}/validate` - Validate a pipeline

## Contributing

Feel free to submit issues and enhancement requests! 