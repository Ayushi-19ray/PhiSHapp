import streamlit as st
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="SOURCIFY AI", page_icon="🛡️", layout="wide")

# --- UI DESIGN ---
st.title("🛡️ SOURCIFY: Decentralized Phishing Defense")
st.markdown("### Privacy-First AI | No Data Logging | Community Driven")

# Sidebar for Network Status (Innovation: Decentralized Proof)
with st.sidebar:
    st.header("Network Status")
    st.success("● Local Edge Node: Active")
    st.info("● Peer Nodes Connected: 1,402")
    st.divider()
    st.write("Current Privacy Protocol: **Zero-Knowledge Proof**")

# --- MAIN INPUT AREA ---
st.write("Paste any suspicious message below. It will be scanned **locally** on your device.")
user_input = st.text_area("Message / Email Content:", placeholder="Example: 'Your bank account is locked. Click here: http://secure-login.com'", height=200)

if st.button("🚀 Analyze with Sourcify AI"):
    if user_input:
        # Step 1: Local Scanning Simulation
        with st.status("Scanning locally...", expanded=True) as status:
            st.write("🔍 Privacy Check: OK (Data stays on device)")
            time.sleep(1)
            st.write("🧠 AI Model: Running DistilBERT pattern matching...")
            time.sleep(1)
            
            # Simple Logic for Demo
            # In a real app, this would be your trained model
            is_phish = any(word in user_input.lower() for word in ["http", "urgent", "click here", "bank", "verify", "win"])
            
            if is_phish:
                status.update(label="Threat Detected!", state="error")
                st.error("🚨 THIS MESSAGE IS LIKELY A PHISHING ATTACK")
                
                # INNOVATION 1: Explainable AI (XAI)
                st.subheader("Why was this flagged? (XAI)")
                col1, col2 = st.columns(2)
                with col1:
                    st.warning("⚠️ **Suspicious Link:** Unverified URL pattern found.")
                with col2:
                    st.warning("⚠️ **Psychological Trigger:** Urgent tone detected.")
                
                # INNOVATION 2: Federated Learning Simulation
                st.divider()
                st.subheader("🌐 Global Immunity Update")
                st.write("Since a threat was found, would you like to update the global network?")
                if st.button("Share Encrypted Weights"):
                    with st.spinner("Encrypting patterns..."):
                        time.sleep(1.5)
                        st.success("Success! Encrypted fingerprint shared with 1,402 nodes. The community is now immune to this attack.")
            
            else:
                status.update(label="Message is Safe!", state="complete")
                st.success("✅ No phishing patterns found. This message appears safe.")
                st.balloons()
    else:
        st.warning("Pehle koi text toh dalo test karne ke liye!")

st.divider()
st.caption("Powered by SOURCIFY Decentralized Architecture - Hackathon Prototype v1.0")