import streamlit as st
import pandas as pd
import os
from datetime import datetime

FILENAME = "orders.csv"

def save_order(data):
    # If file exists, append. If not, create.
    if os.path.exists(FILENAME):
        df = pd.read_csv(FILENAME)
        df = df.append(data, ignore_index=True)
    else:
        df = pd.DataFrame([data])
    df.to_csv(FILENAME, index=False)


st.title("Order Form")

with st.form("order_form"):
    delivery_date = st.date_input("Delivery Date")
    contact_person = st.text_input("Contact Person")
    contact_number = st.text_input("Contact Number")
    email = st.text_input("Email")

    address_line_1 = st.text_input("Address Line 1")
    address_line_2 = st.text_input("Address Line 2")
    suburb = st.text_input("Suburb")
    state = st.selectbox("State", ["NSW", "VIC", "QLD", "SA", "WA", "TAS", "ACT", "NT"])
    postcode = st.text_input("Postcode")

    order_product = st.text_area("Order / Product Details")
    special_requests = st.text_area("Special Requests")
    payment = st.selectbox(
        "Payment Method",
        ["Cash on Delivery", "Bank Transfer", "Credit Card", "PayPal"]
    )

    submitted = st.form_submit_button("Submit Order")

if submitted:
    order_data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Delivery Date": delivery_date,
        "Contact Person": contact_person,
        "Contact Number": contact_number,
        "Email": email,
        "Address Line 1": address_line_1,
        "Address Line 2": address_line_2,
        "Suburb": suburb,
        "State": state,
        "Postcode": postcode,
        "Order/Product": order_product,
        "Special Requests": special_requests,
        "Payment Method": payment
    }

    save_order(order_data)

    st.success("Order saved successfully!")
    st.write("### Saved Information")
    st.write(order_data)

# Optional: Display existing orders
if os.path.exists(FILENAME):
    st.subheader("Existing Orders")
    st.dataframe(pd.read_csv(FILENAME))
