import streamlit as st
import pandas as pd
import os

# Set page configuration
st.set_page_config(page_title="Insurance Dealer Management", layout="wide")

# Title
st.title("🏢 Insurance Dealer Management System")

# CSV file path
csv_file = "dealers.csv"

# Load data function


def load_data():
    if os.path.exists(csv_file):
        return pd.read_csv(csv_file)
    else:
        return pd.DataFrame(columns=["ID", "Name", "Email", "Phone", "License", "Agency"])

# Save data function


def save_data(df):
    df.to_csv(csv_file, index=False)
    st.success("✅ Data saved successfully!")

# Get next ID


def get_next_id(df):
    if len(df) == 0:
        return 1
    return int(df["ID"].max()) + 1


# Initialize session state
if "df" not in st.session_state:
    st.session_state.df = load_data()

# Sidebar menu
st.sidebar.markdown("---")
menu = st.sidebar.radio("📋 Menu", [
                        "📊 View Records", "➕ Add New Record", "✏️ Edit Record", "🗑️ Delete Record"])

# VIEW RECORDS
if menu == "📊 View Records":
    st.header("View All Records")
    df = st.session_state.df

    if len(df) == 0:
        st.info("No records found. Please add a new record.")
    else:
        st.dataframe(df, use_container_width=True)
        st.write(f"**Total Records:** {len(df)}")

        # Download button
        csv_data = df.to_csv(index=False)
        st.download_button(
            label="📥 Download as CSV",
            data=csv_data,
            file_name="dealers.csv",
            mime="text/csv"
        )

# ADD NEW RECORD
elif menu == "➕ Add New Record":
    st.header("Add New Insurance Dealer")

    with st.form("add_form"):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Name *", placeholder="Enter dealer name")
            email = st.text_input("Email *", placeholder="Enter email address")
            phone = st.text_input("Phone *", placeholder="Enter phone number")

        with col2:
            license = st.text_input(
                "License *", placeholder="Enter license number")
            agency = st.text_input("Agency *", placeholder="Enter agency name")

        submitted = st.form_submit_button(
            "➕ Add Record", use_container_width=True)

        if submitted:
            # Validation
            if not all([name, email, phone, license, agency]):
                st.error("❌ All fields are required!")
            elif "@" not in email:
                st.error("❌ Please enter a valid email address!")
            else:
                # Get next ID
                next_id = get_next_id(st.session_state.df)

                # Create new record
                new_record = pd.DataFrame({
                    "ID": [next_id],
                    "Name": [name],
                    "Email": [email],
                    "Phone": [phone],
                    "License": [license],
                    "Agency": [agency]
                })

                # Add to dataframe
                st.session_state.df = pd.concat(
                    [st.session_state.df, new_record], ignore_index=True)

                # Save to CSV
                save_data(st.session_state.df)
                st.balloons()
                st.success(f"✅ Record added successfully! (ID: {next_id})")

# EDIT RECORD
elif menu == "✏️ Edit Record":
    st.header("Edit Insurance Dealer Record")

    df = st.session_state.df

    if len(df) == 0:
        st.info("No records to edit. Please add a record first.")
    else:
        # Select record to edit
        dealer_names = df["Name"].tolist()
        selected_dealer = st.selectbox("Select dealer to edit:", dealer_names)

        # Get selected record
        record_index = df[df["Name"] == selected_dealer].index[0]
        record = df.loc[record_index]

        st.write("---")

        with st.form("edit_form"):
            col1, col2 = st.columns(2)

            with col1:
                name = st.text_input("Name *", value=record["Name"])
                email = st.text_input("Email *", value=record["Email"])
                phone = st.text_input("Phone *", value=record["Phone"])

            with col2:
                license = st.text_input("License *", value=record["License"])
                agency = st.text_input("Agency *", value=record["Agency"])

            submitted = st.form_submit_button(
                "💾 Update Record", use_container_width=True)

            if submitted:
                # Validation
                if not all([name, email, phone, license, agency]):
                    st.error("❌ All fields are required!")
                elif "@" not in email:
                    st.error("❌ Please enter a valid email address!")
                else:
                    # Update record
                    st.session_state.df.loc[record_index, "Name"] = name
                    st.session_state.df.loc[record_index, "Email"] = email
                    st.session_state.df.loc[record_index, "Phone"] = phone
                    st.session_state.df.loc[record_index, "License"] = license
                    st.session_state.df.loc[record_index, "Agency"] = agency

                    # Save to CSV
                    save_data(st.session_state.df)
                    st.success("✅ Record updated successfully!")

# DELETE RECORD
elif menu == "🗑️ Delete Record":
    st.header("Delete Insurance Dealer Record")

    df = st.session_state.df

    if len(df) == 0:
        st.info("No records to delete.")
    else:
        # Select record to delete
        dealer_names = df["Name"].tolist()
        selected_dealer = st.selectbox(
            "Select dealer to delete:", dealer_names)

        # Get selected record details
        record_index = df[df["Name"] == selected_dealer].index[0]
        record = df.loc[record_index]

        st.write("---")
        st.warning("⚠️ Are you sure you want to delete this record?")

        with st.container():
            col1, col2, col3 = st.columns([1, 1, 2])

            with col1:
                if st.button("🗑️ Delete", use_container_width=True, key="delete_btn"):
                    # Delete record
                    st.session_state.df = st.session_state.df.drop(
                        record_index).reset_index(drop=True)

                    # Save to CSV
                    save_data(st.session_state.df)
                    st.success(f"✅ Record deleted successfully!")

            with col2:
                st.button("❌ Cancel", use_container_width=True,
                          key="cancel_btn")

# Footer
st.markdown("---")
st.markdown("*Insurance Dealer Management System v1.0*")
