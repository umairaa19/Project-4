import streamlit as st
import pandas as pd

# Set Page Config
st.set_page_config(page_title="Contact Book", page_icon="📞", layout="centered")

# Custom CSS for a beautiful UI
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #fdfbfb 0%, #ebedee 100%);
    }
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #2b2b2b;
        color: #ffffff;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #f1f1f1 !important;
    }
    /* Buttons */
    div.stButton > button:first-child {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        transition: all 0.3s ease;
        font-weight: 600;
    }
    div.stButton > button:first-child:hover {
        background-color: #45a049;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        color: white;
    }
    /* Input fields */
    .stTextInput > div > div > input {
        border-radius: 8px;
        border: 1px solid #ccc;
    }
    /* Expander / Cards */
    .streamlit-expanderHeader {
        background-color: white;
        border-radius: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        font-weight: 600;
        color: #333;
    }
    .streamlit-expanderContent {
        background-color: #f9f9f9;
        border-bottom-left-radius: 8px;
        border-bottom-right-radius: 8px;
    }
    /* Titles */
    h1 {
        color: #2c3e50;
        font-family: 'Inter', sans-serif;
    }
    /* Success Messages */
    .stSuccess {
        background-color: #d4edda;
        color: #155724;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'contacts' not in st.session_state:
    st.session_state.contacts = {}

def main():
    st.sidebar.title("📞 Contact Book")
    st.sidebar.markdown("---")
    
    # Navigation
    menu = ["View Contacts", "Add New Contact", "Edit Contact", "Delete Contact"]
    choice = st.sidebar.radio("Navigation", menu)

    st.sidebar.markdown("---")
    st.sidebar.info("A beautiful, interactive Contact Book built with Streamlit.")

    if choice == "Add New Contact":
        st.title("➕ Add New Contact")
        st.markdown("Please fill in the details below to add a new contact.")
        
        with st.form(key='add_form'):
            name = st.text_input("Name", placeholder="John Doe")
            address = st.text_input("Address", placeholder="123 Main St, City, Country")
            phone = st.text_input("Phone Number", placeholder="+1 234 567 890")
            email = st.text_input("Email Address", placeholder="john.doe@example.com")
            
            submit_button = st.form_submit_button(label='Save Contact')
            
            if submit_button:
                if name.strip() == "":
                    st.error("Name cannot be empty!")
                elif name in st.session_state.contacts:
                    st.warning(f"Contact '{name}' already exists. Use the Edit tab to modify it.")
                else:
                    st.session_state.contacts[name] = {
                        'address': address,
                        'phone': phone,
                        'email': email
                    }
                    st.success(f"Contact details for **{name}** saved successfully \N{check mark}")

    elif choice == "View Contacts":
        st.title("📖 Your Contacts")
        
        if not st.session_state.contacts:
            st.info("You don't have any contacts saved! Consider adding a few new contacts.")
        else:
            # We can use tabs to view either as Cards or a Table
            tab1, tab2 = st.tabs(["📇 Card View", "📋 Table View"])
            
            with tab1:
                for name, details in st.session_state.contacts.items():
                    with st.expander(f"👤 {name}"):
                        st.markdown(f"**Address:** {details['address']}")
                        st.markdown(f"**Phone:** {details['phone']}")
                        st.markdown(f"**Email:** {details['email']}")
                        
            with tab2:
                # Convert dictionary to DataFrame for table view
                df = pd.DataFrame.from_dict(st.session_state.contacts, orient='index')
                df.index.name = 'Name'
                df.reset_index(inplace=True)
                # Rename columns for display
                df.rename(columns={'address': 'Address', 'phone': 'Phone Number', 'email': 'Email Address'}, inplace=True)
                st.dataframe(df, use_container_width=True, hide_index=True)

    elif choice == "Edit Contact":
        st.title("✏️ Edit Contact")
        
        if not st.session_state.contacts:
            st.info("You don't have any contacts saved! Consider adding a few new contacts.")
        else:
            contact_names = list(st.session_state.contacts.keys())
            name_edit = st.selectbox("Select a contact to edit:", contact_names)
            
            if name_edit:
                st.markdown(f"### Editing details for: **{name_edit}**")
                
                # Fetch current details
                current_details = st.session_state.contacts[name_edit]
                
                with st.form(key='edit_form'):
                    new_address = st.text_input("Address", value=current_details['address'])
                    new_phone = st.text_input("Phone Number", value=current_details['phone'])
                    new_email = st.text_input("Email Address", value=current_details['email'])
                    
                    update_button = st.form_submit_button(label='Update Contact')
                    
                    if update_button:
                        st.session_state.contacts[name_edit] = {
                            'address': new_address,
                            'phone': new_phone,
                            'email': new_email
                        }
                        st.success(f"Contact details for **{name_edit}** updated successfully \N{check mark}")

    elif choice == "Delete Contact":
        st.title("🗑️ Delete Contact")
        
        if not st.session_state.contacts:
            st.info("You don't have any contacts saved! Consider adding a few new contacts.")
        else:
            contact_names = list(st.session_state.contacts.keys())
            
            st.markdown("### Delete a specific contact")
            with st.form(key='delete_single_form'):
                name_del = st.selectbox("Select contact to delete:", contact_names)
                del_button = st.form_submit_button(label='Delete Selected Contact')
                
                if del_button:
                    if name_del in st.session_state.contacts:
                        del st.session_state.contacts[name_del]
                        st.success(f"Contact **{name_del}** deleted successfully \N{check mark}")
                        # Use experimental_rerun to refresh UI after deletion
                        st.rerun()

            st.markdown("---")
            st.markdown("### Delete All Contacts")
            st.warning("⚠️ This action cannot be undone.")
            
            with st.form(key='delete_all_form'):
                confirmation = st.text_input("Type 'CONFIRM' to delete all contacts:")
                del_all_button = st.form_submit_button(label='Delete All Contacts')
                
                if del_all_button:
                    if confirmation == "CONFIRM":
                        st.session_state.contacts.clear()
                        st.success("All of your contacts were deleted successfully \N{check mark}")
                        st.rerun()
                    else:
                        st.error("Type 'CONFIRM' exactly to proceed.")

if __name__ == '__main__':
    main()
