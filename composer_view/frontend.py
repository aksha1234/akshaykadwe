import streamlit as st
import requests
import json
from typing import Dict, Any, List

# API endpoint
API_URL = "http://localhost:8000"

def create_pipeline(name: str, description: str, components: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create a new pipeline"""
    pipeline = {
        "name": name,
        "description": description,
        "components": components,
        "metadata": {}
    }
    response = requests.post(f"{API_URL}/pipelines/", json=pipeline)
    return response.json()

def get_pipelines() -> List[Dict[str, Any]]:
    """Get all pipelines"""
    response = requests.get(f"{API_URL}/pipelines/")
    return response.json()

def get_pipeline(name: str) -> Dict[str, Any]:
    """Get a specific pipeline"""
    response = requests.get(f"{API_URL}/pipelines/{name}")
    return response.json()

def update_pipeline(name: str, pipeline: Dict[str, Any]) -> Dict[str, Any]:
    """Update a pipeline"""
    response = requests.put(f"{API_URL}/pipelines/{name}", json=pipeline)
    return response.json()

def delete_pipeline(name: str) -> Dict[str, Any]:
    """Delete a pipeline"""
    response = requests.delete(f"{API_URL}/pipelines/{name}")
    return response.json()

def validate_pipeline(name: str) -> Dict[str, Any]:
    """Validate a pipeline"""
    response = requests.post(f"{API_URL}/pipelines/{name}/validate")
    return response.json()

# Streamlit UI
st.title("RAG Pipeline Composer")

# Sidebar for navigation
page = st.sidebar.selectbox(
    "Choose a page",
    ["Create Pipeline", "View Pipelines", "Edit Pipeline", "Delete Pipeline"]
)

if page == "Create Pipeline":
    st.header("Create New Pipeline")
    
    name = st.text_input("Pipeline Name")
    description = st.text_area("Description")
    
    # Component creation
    st.subheader("Components")
    num_components = st.number_input("Number of Components", min_value=1, value=1)
    
    components = []
    for i in range(int(num_components)):
        st.write(f"Component {i+1}")
        component = {
            "name": st.text_input(f"Name", key=f"name_{i}"),
            "type": st.selectbox(
                f"Type",
                ["Document Loader", "Text Splitter", "Embeddings", "Vector Store", "LLM", "Output Processor"],
                key=f"type_{i}"
            ),
            "config": {},
            "connections": []
        }
        components.append(component)
    
    if st.button("Create Pipeline"):
        if name and components:
            try:
                result = create_pipeline(name, description, components)
                st.success("Pipeline created successfully!")
            except Exception as e:
                st.error(f"Error creating pipeline: {str(e)}")
        else:
            st.warning("Please fill in all required fields")

elif page == "View Pipelines":
    st.header("Available Pipelines")
    
    try:
        pipelines = get_pipelines()
        for pipeline in pipelines:
            with st.expander(pipeline["name"]):
                st.json(pipeline)
                
                if st.button("Validate", key=f"validate_{pipeline['name']}"):
                    validation = validate_pipeline(pipeline["name"])
                    st.json(validation)
    except Exception as e:
        st.error(f"Error fetching pipelines: {str(e)}")

elif page == "Edit Pipeline":
    st.header("Edit Pipeline")
    
    try:
        pipelines = get_pipelines()
        pipeline_names = [p["name"] for p in pipelines]
        selected_pipeline = st.selectbox("Select Pipeline", pipeline_names)
        
        if selected_pipeline:
            pipeline = get_pipeline(selected_pipeline)
            
            # Edit form
            new_name = st.text_input("Name", pipeline["name"])
            new_description = st.text_area("Description", pipeline["description"])
            
            # Edit components
            st.subheader("Components")
            for i, component in enumerate(pipeline["components"]):
                st.write(f"Component {i+1}")
                component["name"] = st.text_input(f"Name", component["name"], key=f"edit_name_{i}")
                component["type"] = st.selectbox(
                    f"Type",
                    ["Document Loader", "Text Splitter", "Embeddings", "Vector Store", "LLM", "Output Processor"],
                    index=["Document Loader", "Text Splitter", "Embeddings", "Vector Store", "LLM", "Output Processor"].index(component["type"]),
                    key=f"edit_type_{i}"
                )
            
            if st.button("Update Pipeline"):
                updated_pipeline = {
                    "name": new_name,
                    "description": new_description,
                    "components": pipeline["components"],
                    "metadata": pipeline.get("metadata", {})
                }
                result = update_pipeline(selected_pipeline, updated_pipeline)
                st.success("Pipeline updated successfully!")
    except Exception as e:
        st.error(f"Error editing pipeline: {str(e)}")

elif page == "Delete Pipeline":
    st.header("Delete Pipeline")
    
    try:
        pipelines = get_pipelines()
        pipeline_names = [p["name"] for p in pipelines]
        selected_pipeline = st.selectbox("Select Pipeline to Delete", pipeline_names)
        
        if st.button("Delete Pipeline"):
            if selected_pipeline:
                result = delete_pipeline(selected_pipeline)
                st.success(f"Pipeline {selected_pipeline} deleted successfully!")
    except Exception as e:
        st.error(f"Error deleting pipeline: {str(e)}") 