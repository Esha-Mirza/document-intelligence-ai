import streamlit as st
import requests

st.set_page_config(
    page_title="Document Intelligence",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Document Intelligence Workspace")
st.markdown("*Upload documents for multi-agent analysis*")

with st.sidebar:
    st.header("🤖 Agents")
    st.write("""
    - 📝 **Summary Agent** - Generates document summary
    - 🚨 **Red Flag Detector** - Identifies risks and concerns
    - 📋 **Decision Extractor** - Extracts action items
    """)

    st.header("📁 Supported Formats")
    st.write("""
    - PDF (.pdf)
    - Word (.docx)
    - Text (.txt)
    """)

uploaded_file = st.file_uploader(
    "📤 Upload a document",
    type=["pdf", "docx", "txt"]
)

if uploaded_file:
    st.success(f"✅ Uploaded: {uploaded_file.name}")

    if st.button("🔍 Analyze Document", type="primary"):
        with st.spinner("🧠 Analyzing document..."):
            try:
                # Send filename + bytes + content-type so the backend can
                # correctly detect the file type (this was the bug before —
                # sending raw bytes alone defaults to application/octet-stream)
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type,
                    )
                }
           
                response = requests.post(
                    "http://localhost:8000/analyze/",
                    files=files,
                    timeout=400
                    )
                
                if response.status_code == 200:
                    data = response.json()

                    if "error" in data:
                        st.error(f"Backend error: {data['error']}")
                    else:
                        st.subheader("📝 Summary")
                        st.info(data.get("summary", "N/A"))

                        st.subheader("🚨 Red Flags")
                        st.info(data.get("redflags", "N/A"))

                        st.subheader("📋 Decisions")
                        st.info(data.get("decisions", "N/A"))

                        # Download results
                        export = f"""=== DOCUMENT ANALYSIS ===

Summary:
{data.get('summary', 'N/A')}

Red Flags:
{data.get('redflags', 'N/A')}

Decisions:
{data.get('decisions', 'N/A')}
"""
                        st.download_button(
                            label="📥 Download Analysis",
                            data=export,
                            file_name="document_analysis.txt",
                            mime="text/plain"
                        )
                else:
                    st.error(f"Error: {response.status_code}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

st.caption("📄 Document Intelligence | Powered by TinyLlama via Ollama")