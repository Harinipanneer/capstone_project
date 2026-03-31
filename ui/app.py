# import streamlit as st
# import requests

# API_URL = "http://127.0.0.1:8000/api/v1/query"

# st.title("💬 RAG Chatbot")

# query = st.text_input("Ask your question")

# if st.button("Ask"):
#     response = requests.post(API_URL, json={"query": query})

#     if response.status_code == 200:
#         try:
#             data = response.json()

#             if "result" in data:
#                 st.write("### Answer:")
#                 st.write(data["result"])
#             else:
#                 st.error(data.get("error", "Unknown error"))

#         except:
#             st.error("Invalid response")
#             st.write(response.text)

#     else:
#         st.error("API failed")
#         st.write(response.text)

import streamlit as st
import requests

# API URL to interact with your FastAPI server
API_URL = "http://127.0.0.1:8000/api/v1/query"

st.title("💬 Financial Advisory Chatbot")

# Static customer profiles for 3 members
customer_profiles = {
    "CUST001": {
        "customer_id": "CUST001",
        "age": 28,
        "income": 80000,
        "employment": "Salaried",
        "risk_appetite": "Medium"
    },
    "CUST002": {
        "customer_id": "CUST002",
        "age": 35,
        "income": 120000,
        "employment": "Self-Employed",
        "risk_appetite": "High"
    },
    "CUST003": {
        "customer_id": "CUST003",
        "age": 45,
        "income": 50000,
        "employment": "Unemployed",
        "risk_appetite": "Low"
    }
}

# Let the user choose between the 3 profiles using a toggle button
selected_customer_id = st.selectbox("Select Customer Profile", list(customer_profiles.keys()))

# Get the selected customer profile data
customer_profile = customer_profiles[selected_customer_id]

# Display the selected customer profile
st.subheader(f"Customer Profile: {selected_customer_id}")
st.write(f"**Age**: {customer_profile['age']}")
st.write(f"**Income**: {customer_profile['income']}")
st.write(f"**Employment**: {customer_profile['employment']}")
st.write(f"**Risk Appetite**: {customer_profile['risk_appetite']}")

# Query section for asking questions
query = st.text_input("Ask your financial question")

# When the user clicks 'Submit', we send the data to the backend
if st.button("Submit"):
    data = {
        "question": query,
        "customer_profile": customer_profile,
        "goals": [],  # No goals, just for the current context
        "existing_investments": {},  # No investments, just for the current context
        "liabilities": {},  # No liabilities, just for the current context
        "monthly_expenses": 0,  # No monthly expenses input
        "credit_score": 0  # No credit score input
    }

    # Sending the data to the backend API
    response = requests.post(API_URL, json=data)
    
    # Handle the response from the API
    if response.status_code == 200:
        try:
            data = response.json()

            if "result" in data:
                st.write("### Answer:")
                st.write(data["result"])
            else:
                st.error(data.get("error", "Unknown error"))

        except Exception as e:
            st.error("Invalid response")
            st.write(response.text)

    else:
        st.error("API failed")
        st.write(response.text)