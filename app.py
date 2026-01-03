import os
from flask import Flask, request, redirect, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # This is the "Lead Generator" dashboard logic we built earlier
    return "LeadKonnekt is Active! This is where your lead list will appear."

@app.route('/auth/callback')
def callback():
    # This handles the Shopify handshake
    return "Authenticated! Return to your Shopify Admin."

if __name__ == "__main__":
    app.run()
