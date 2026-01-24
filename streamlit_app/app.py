import streamlit as st
import json
import time

# Mock response for testing
MOCK_RESPONSE = {
    "problem_type": "sorting_searching.binary_search",
    "steps": [
        {
            "context_needed": ["concept"],
            "id": 1,
            "task": "Define binary search and describe the conditions under which it can be applied.",
            "type": "definition"
        },
        {
            "context_needed": ["diagrams", "example"],
            "id": 2,
            "task": "Illustrate a step-by-step visual example of binary search on a sorted array.",
            "type": "visualization"
        },
        {
            "context_needed": ["code_examples"],
            "id": 3,
            "task": "Write a simple iterative implementation of binary search in a programming language of choice.",
            "type": "implementation"
        },
        {
            "context_needed": ["concept"],
            "id": 4,
            "task": "Analyze the time and space complexity of the binary search algorithm.",
            "type": "complexity"
        },
        {
            "context_needed": ["problem_sets"],
            "id": 5,
            "task": "Provide two practice problems: one to find the first occurrence of a target, and another to handle duplicate targets.",
            "type": "practice"
        }
    ]
}

def load_model():
    # Placeholder for model loading
    # In a real scenario, we would load the Unsloth model here
    # model, tokenizer = FastLanguageModel.from_pretrained(...)
    return None, None

def generate_plan(model, tokenizer, question, category, pattern, difficulty):
    # Placeholder for generation
    # inputs = tokenizer(...)
    # outputs = model.generate(...)
    # return tokenizer.decode(...)

    # Simulate processing time
    time.sleep(1)
    return MOCK_RESPONSE

st.set_page_config(page_title="DSA Tutor AI", layout="wide")

st.title("🤖 DSA Tutor AI")
st.markdown("Generates a structured teaching plan for Data Structures and Algorithms problems.")

with st.sidebar:
    st.header("Configuration")
    category = st.selectbox("Category", ["sorting_searching", "dynamic_programming", "graphs", "trees", "arrays_strings"])
    pattern = st.text_input("Pattern", value="binary_search")
    difficulty = st.select_slider("Difficulty", options=["easy", "medium", "hard"])

question = st.text_area("Enter your DSA question here:", height=150, placeholder="Explain binary search algorithm...")

if st.button("Generate Teaching Plan", type="primary"):
    if not question:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating plan..."):
            # model, tokenizer = load_model()
            # plan = generate_plan(model, tokenizer, question, category, pattern, difficulty)
            plan = generate_plan(None, None, question, category, pattern, difficulty)

            st.success("Plan generated!")

            st.subheader("Structured Teaching Plan")

            # Display metadata
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Problem Type:** {plan.get('problem_type', 'Unknown')}")

            # Display steps
            steps = plan.get("steps", [])
            for step in steps:
                with st.expander(f"Step {step['id']}: {step['type'].title()}", expanded=True):
                    st.write(f"**Task:** {step['task']}")
                    if step.get('context_needed'):
                        st.caption(f"Context needed: {', '.join(step['context_needed'])}")

            # Raw JSON view
            with st.expander("View Raw JSON"):
                st.json(plan)
