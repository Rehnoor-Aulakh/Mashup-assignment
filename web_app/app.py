import flask
import os
import zipfile
import re
import smtplib
from email.message import EmailMessage


app = flask.Flask(__name__)

def check_address_format(user_address):
    regex_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(regex_pattern, user_address)


@app.route('/')
def index_page():
    return """
    <html>
    <head>
        <title>Mashup Generator</title>
    </head>
    <body style="font-family: Arial; text-align:center; margin-top:50px;">
        <h2>Mashup Generator</h2>
        <form action="/mashup" method="post">
            <input type="text" name="singer" placeholder="Singer Name" required><br><br>
            <input type="number" name="number" placeholder="Number of Videos (>10)" required><br><br>
            <input type="number" name="duration" placeholder="Duration in Seconds (>20)" required><br><br>
            <input type="email" name="email" placeholder="Your Email" required><br><br>
            <button type="submit">Generate Mashup</button>
        </form>
    </body>
    </html>
    """


def transmit_message(target_address, resource_path):
    source_account = "yourgmail@gmail.com"
    auth_token = "your_app_password_here"

    mail_obj = EmailMessage()
    mail_obj["Subject"] = "Your Mashup File"
    mail_obj["From"] = source_account
    mail_obj["To"] = target_address
    mail_obj.set_content("Please find your mashup file attached.")

    with open(resource_path, "rb") as f:
        binary_content = f.read()
        attachment_name = os.path.basename(resource_path)

    mail_obj.add_attachment(binary_content,
                       maintype="application",
                       subtype="zip",
                       filename=attachment_name)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(source_account, auth_token)
        smtp.send_message(mail_obj)


@app.route('/mashup', methods=['POST'])
def process_request():
    print("MASHUP ROUTE HIT")

    artist_name = flask.request.form.get('singer')
    video_count = flask.request.form.get('number')
    clip_length = flask.request.form.get('duration')
    user_address = flask.request.form.get('email')

    print("Inputs:", artist_name, video_count, clip_length, user_address)


    if not artist_name or not video_count or not clip_length or not user_address:
        return flask.jsonify({"error": "All fields required"}), 400

    if not check_address_format(user_address):
        return flask.jsonify({"error": "Invalid email"}), 400

    try:
        video_count = int(video_count)
        clip_length = int(clip_length)
    except:
        return flask.jsonify({"error": "Number and Duration must be integers"}), 400

    if video_count <= 10 or clip_length <= 20:
        return flask.jsonify({"error": "Number >10 and Duration >20 required"}), 400

    # Here call mashup logic (reuse CLI functions)

    from flask import send_file
    import zipfile

    result_audio = "mashup_output.mp3"
    result_archive = "mashup_output.zip"

    # Dummy file for testing (replace later with real mashup logic)
    with open(result_audio, "w") as f:
        f.write("Dummy mashup file")

    with zipfile.ZipFile(result_archive, 'w') as zipf:
        zipf.write(result_audio)

    try:
        transmit_message(user_address, result_archive)
        return f"""
        <h3 style='color:green;'>Mashup sent successfully to {user_address}</h3>
        <a href="/">Go Back</a>
        """
    except Exception as e:
        return f"""
        <h3 style='color:red;'>Error: {str(e)}</h3>
        <a href="/">Go Back</a>
        """


if __name__ == "__main__":
    app.run(debug=True, port=8080)

