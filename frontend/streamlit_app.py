import streamlit as st
import requests
import threading
import uvicorn
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from backend.app.main import app as fastapi_app


def start_backend():
    uvicorn.run(
        fastapi_app,
        host="127.0.0.1",
        port=8000,
        log_level="warning"
    )


threading.Thread(target=start_backend, daemon=True).start()

st.set_page_config(
    page_title="AI Workflow Runner",
    layout="centered"
)

st.title("AI Workflow Runner")
st.caption("Internal AI workflow powered by automatic model chaining"
           )

prompt = st.text_area(
    "Task Description",
    placeholder="Describe the task you want the AI to perform...",
    height=150
)

if st.button("Run Workflow", use_container_width=True):
    if not prompt.strip():
        st.warning("Please enter a task description.")
    else:
        with st.spinner("Running AI workflow..."):
            response = requests.post(
                "http://localhost:8000/api/workflow/run",
                json={"prompt": prompt},
                timeout=60
            )

        if response.status_code != 200:
            st.error("Backend error. Please try again.")
        else:
            result = response.json()
            output_text = result.get("final_output", "")
            execution = result.get("execution", {})

            # ---------- Main Output ----------
            st.subheader("Result")

            if "```" in output_text or "def " in output_text:
                st.markdown(output_text)
            else:
                st.write(output_text)

            # ---------- Workflow Details ----------
            with st.expander("Workflow Details"):
                st.markdown("### Execution Pipeline")

                if execution.get("minimax") == "failed":
                    st.markdown(
                        """
                        - **MiniMax M2**: ❌ Not executed  
                          _Reason_: Account-level credit restrictions  
                        - **DevStral Small 2**: ✅ Executed as fallback generator
                        """
                    )
                else:
                    st.markdown(
                        """
                        - **MiniMax M2**: ✅ Executed (primary reasoning)
                        - **DevStral Small 2**: ✅ Executed (refinement)
                        """
                    )

                st.caption(
                    "Model orchestration and fallback handling are performed automatically behind the scenes."
                )

st.divider()
st.caption("Built and maintained by **Bhagirath Joshi🧡**")
