# credit-monthly-payment.py

import streamlit as st

st.title("Credit Monthly Payment Calculator")

P = st.number_input("Enter the principal amount (P):", min_value=0.0, format="%.2f")
r_percent = st.number_input("Enter the annual interest rate (as %):", min_value=0.0, format="%.2f")
n = st.number_input("Enter the number of months to repay the credit (n):", min_value=1, format="%d")

if P > 0 and r_percent > 0 and n > 0:
    r = (r_percent / 100) / 12
    A = P * (r * (1 + r)**n) / ((1 + r)**n - 1)
    total_payment = A * n
    total_interest = total_payment - P

    st.write(f"💰 The monthly payment is: **{A:.2f} TL**")
    st.write(f"💸 Total repayment: **{total_payment:.2f} TL**")
    st.write(f"📈 Total interest paid: **{total_interest:.2f} TL**")