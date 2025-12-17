import streamlit as st

st.set_page_config(page_title="Safe To Do This?", layout="centered")

st.title("Safe To Do This?")
st.subheader("A simple risk check before you commit money")

st.markdown("---")

capital = st.number_input("Total Capital (€)", min_value=0.0, value=10000.0)

loss_type = st.radio("Maximum Allowed Loss Type", ["Percentage (%)", "Absolute (€)"])

if loss_type == "Percentage (%)":
    max_loss_percent = st.number_input("Max Loss (%)", min_value=0.0, value=5.0)
    max_allowed_loss = capital * (max_loss_percent / 100)
else:
    max_allowed_loss = st.number_input("Max Loss (€)", min_value=0.0, value=500.0)

planned_risk = st.number_input("Planned Action Risk (€)", min_value=0.0, value=200.0)
current_losses = st.number_input("Current Losses (€)", min_value=0.0, value=0.0)

st.markdown("---")

if st.button("Check Risk"):
    effective_loss = planned_risk + current_losses
    remaining_room = max_allowed_loss - effective_loss

    if effective_loss > max_allowed_loss:
        st.error("❌ NOT SAFE")
        st.write(
            f"This action would exceed your allowed loss by **€{abs(remaining_room):.2f}**."
        )
    else:
        st.success("✅ SAFE")
        st.write(
            f"You are still **€{remaining_room:.2f}** below your maximum allowed loss."
        )

    st.markdown("---")
    st.caption("This tool does not provide financial advice. It only checks numbers you enter.")
