import streamlit as st
from ai_engine import get_ai_response

st.set_page_config(
	page_title="Kush Agent",
	page_icon="📱",
	layout="centered"
)

# Initialize session
if "logged_in" not in st.session_state:
	st.session_state["logged_in"] = False

if "chat_history" not in st.session_state:
	st.session_state["chat_history"] = []

# App title
st.title("📱 Kush Agent")
st.caption("Your Personal AI Assistant")

# Login system
if not st.session_state["logged_in"]:

	st.subheader("Login / লগইন")

	language = st.selectbox(
		"Choose Language / ভাষা নির্বাচন করুন",
		["বাংলা", "English", "हिन्दी"]
	)

	mobile = st.text_input(
		"Mobile Number",
		placeholder="Enter your mobile number"
	)

	otp = st.text_input(
		"Enter OTP",
		placeholder="Enter 6-digit OTP",
		max_chars=6
	)

	if st.button("Login / লগইন"):

		if len(mobile) == 10 and mobile.isdigit():

			if len(otp) == 6 and otp.isdigit():

				st.session_state["logged_in"] = True
				st.session_state["mobile"] = mobile
				st.session_state["language"] = language

				st.success("Login successful!")
				st.rerun()

			else:
				st.error("Please enter a valid 6-digit OTP.")

		else:
			st.error("Please enter a valid 10-digit mobile number.")

# AI Dashboard
else:

	st.success("Welcome to Kush Agent!")

	st.write("Mobile:", st.session_state["mobile"])

	st.divider()

	st.subheader("🤖 Kush AI Assistant")

	# Display previous messages
	for message in st.session_state["chat_history"]:

		with st.chat_message(message["role"]):
			st.markdown(message["content"])

	# Chat input
	user_message = st.chat_input(
		"Ask Kush Agent anything..."
	)

	if user_message:

		# Show user message
		st.session_state["chat_history"].append({
			"role": "user",
			"content": user_message
		})

		with st.chat_message("user"):
			st.markdown(user_message)

		# Get AI response
		with st.chat_message("assistant"):

			with st.spinner("Kush Agent is thinking..."):

				try:
					previous_history = (
						st.session_state["chat_history"][:-1]
					)

					response = get_ai_response(
						user_message,
						chat_history=previous_history
					)

					st.markdown(response)

					st.session_state["chat_history"].append({
						"role": "assistant",
						"content": response
					})

				except Exception as e:
					st.error(f"AI Error: {e}")

		st.rerun()

	st.divider()

	# Clear chat
	if st.button("🗑️ Clear Chat"):
		st.session_state["chat_history"] = []
		st.rerun()

	# Logout
	if st.button("Logout / লগআউট"):

		st.session_state["logged_in"] = False
		st.session_state["chat_history"] = []

		st.session_state.pop("mobile", None)
		st.session_state.pop("language", None)

		st.rerun()
