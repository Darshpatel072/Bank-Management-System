import streamlit as st
from bank import Bank


Bank.load_data()
user = Bank()

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .block-container {
        max-width: 1100px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.08);
        padding: 12px;
        border-radius: 10px;
    }

    div.stButton > button {
        min-height: 38px;
        border-radius: 8px;
    }

    div[data-testid="stForm"] {
        border-radius: 10px;
    }

    h1 {
        padding-bottom: 0;
    }
</style>
""", unsafe_allow_html=True)


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "account_no" not in st.session_state:
    st.session_state.account_no = None

if "flash_message" not in st.session_state:
    st.session_state.flash_message = None

if "flash_type" not in st.session_state:
    st.session_state.flash_type = "success"


def show_flash_message():
    message = st.session_state.flash_message

    if message:
        if st.session_state.flash_type == "success":
            st.success(message)
        else:
            st.error(message)

        st.session_state.flash_message = None


def logout():
    st.session_state.logged_in = False
    st.session_state.account_no = None
    st.rerun()


def get_logged_user():
    return next(
        (
            account for account in Bank.data
            if account["accountNo."] == st.session_state.account_no
        ),
        None
    )


st.title("🏦 Bank Management System")
st.caption("Secure • Simple • Smart Banking")

st.divider()


if not st.session_state.logged_in:

    login_tab, create_tab = st.tabs([
        "🔐 Login",
        "➕ Create Account"
    ])

    with login_tab:

        st.subheader("Welcome Back")
        st.caption("Login to access your bank account.")

        with st.form("login_form"):

            account_no = st.text_input(
                "Account Number",
                placeholder="Enter your account number"
            )

            pin = st.text_input(
                "4-Digit PIN",
                type="password",
                max_chars=4
            )

            login_button = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if login_button:

            account = Bank.find_account(
                account_no.strip(),
                pin
            )

            if account:
                st.session_state.logged_in = True
                st.session_state.account_no = account["accountNo."]

                st.session_state.flash_message = "Login successful!"
                st.session_state.flash_type = "success"

                st.rerun()

            else:
                st.error("Invalid account number or PIN.")

    with create_tab:

        st.subheader("Create Your Bank Account")
        st.caption("Fill in the details to open a new account.")

        with st.form("create_account_form"):

            name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=18
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            pin = st.text_input(
                "Create 4-Digit PIN",
                type="password",
                max_chars=4
            )

            create_button = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

        if create_button:

            success, result = user.Createaccount(
                name,
                age,
                email,
                pin
            )

            if success:

                st.success("Account created successfully!")

                st.subheader("Your Account Details")

                st.code(
                    f"Name: {result['name']}\n"
                    f"Account Number: {result['accountNo.']}\n"
                    f"Initial Balance: ₹{result['balance']}"
                )

                st.warning(
                    "Please save your account number. "
                    "You will need it to log in."
                )

            else:
                st.error(result)


else:

    userdata = get_logged_user()

    if userdata is None:
        logout()

    show_flash_message()

    st.subheader(f"Welcome, {userdata['name']} 👋")

    col1, col2 = st.columns([3, 1])

    with col1:
        st.caption(
            f"Account Number: {userdata['accountNo.']}"
        )

    with col2:
        if st.button("Logout", use_container_width=True):
            logout()

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Available Balance",
            f"₹{userdata['balance']:,}"
        )

    with col2:
        st.metric(
            "Account Holder",
            userdata["name"]
        )

    with col3:
        st.metric(
            "Account Status",
            "Active"
        )

    st.divider()

    deposit_tab, withdraw_tab, details_tab, update_tab, delete_tab = st.tabs([
        "💰 Deposit",
        "💸 Withdraw",
        "👤 Account Details",
        "⚙️ Update Account",
        "🗑️ Delete Account"
    ])

    with deposit_tab:

        st.subheader("Deposit Money")

        with st.form("deposit_form", clear_on_submit=True):

            amount = st.number_input(
                "Enter Deposit Amount (₹)",
                min_value=1,
                max_value=10000,
                value=100,
                step=1
            )

            deposit_button = st.form_submit_button(
                "Deposit Money",
                use_container_width=True
            )

        if deposit_button:

            success, message = user.depositmoney(
                userdata,
                amount
            )

            if success:
                st.session_state.flash_message = message
                st.session_state.flash_type = "success"
                st.rerun()

            else:
                st.error(message)

    with withdraw_tab:

        st.subheader("Withdraw Money")

        with st.form("withdraw_form", clear_on_submit=True):

            amount = st.number_input(
                "Enter Withdrawal Amount (₹)",
                min_value=1,
                max_value=10000000,
                value=100,
                step=1
            )

            withdraw_button = st.form_submit_button(
                "Withdraw Money",
                use_container_width=True
            )

        if withdraw_button:

            success, message = user.withdrawmoney(
                userdata,
                amount
            )

            if success:
                st.session_state.flash_message = message
                st.session_state.flash_type = "success"
                st.rerun()

            else:
                st.error(message)

    with details_tab:

        st.subheader("Account Information")

        col1, col2 = st.columns(2)

        with col1:

            st.write("**Full Name**")
            st.write(userdata["name"])

            st.write("**Email Address**")
            st.write(userdata["email"])

            st.write("**Age**")
            st.write(userdata["age"])

        with col2:

            st.write("**Account Number**")
            st.code(userdata["accountNo."])

            st.write("**Available Balance**")
            st.success(f"₹{userdata['balance']:,}")

    with update_tab:

        st.subheader("Update Account Details")

        with st.form("update_form", clear_on_submit=True):

            new_name = st.text_input(
                "Full Name",
                value=userdata["name"]
            )

            new_email = st.text_input(
                "Email Address",
                value=userdata["email"]
            )

            new_pin = st.text_input(
                "Enter New PIN",
                type="password",
                max_chars=4,
                placeholder="Leave empty to keep current PIN"
            )

            update_button = st.form_submit_button(
                "Update Account",
                use_container_width=True
            )

        if update_button:

            success, message = user.updatedetails(
                userdata,
                new_name,
                new_email,
                new_pin
            )

            if success:
                st.session_state.flash_message = message
                st.session_state.flash_type = "success"
                st.rerun()

            else:
                st.error(message)

    with delete_tab:

        st.subheader("Delete Account")

        st.warning(
            "Deleting your account will permanently remove "
            "its information from the database."
        )

        with st.form("delete_form"):

            confirmation = st.checkbox(
                "I confirm that I want to delete my account."
            )

            delete_button = st.form_submit_button(
                "Delete Account",
                use_container_width=True
            )

        if delete_button:

            if confirmation:

                user.Delete(userdata)

                st.session_state.flash_message = (
                    "Account deleted successfully."
                )

                st.session_state.flash_type = "success"

                st.session_state.logged_in = False
                st.session_state.account_no = None

                st.rerun()

            else:
                st.error(
                    "Please confirm before deleting your account."
                )


st.divider()
st.caption("Bank Management System | Streamlit Application")

