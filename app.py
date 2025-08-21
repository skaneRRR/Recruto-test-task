from flask import Flask, request, Response
import html

app = Flask(__name__)

@app.route("/", methods=["GET"])
def hello():
    name = request.args.get("name", "Recruto")
    message = request.args.get("message", "Давай_дружить")

    safe_name = html.escape(name)
    safe_message = html.escape(message)

    return Response(
        f"Hello {safe_name}! {safe_message}!",
        content_type="text/html;charset=utf-8"
    )
if(__name__) == "__main__":
    app.run(host="0.0.0.0", port=3000)