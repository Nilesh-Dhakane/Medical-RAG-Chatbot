from flask import redirect,render_template,request, session,Flask, url_for
from dotenv import load_dotenv
from src.componants.retriever import create_qa_chain
import os
from src.common.logger import get_logger

load_dotenv()

HF_TOKEN = os.environ.get("HF_TOKEN")
app = Flask(__name__)

app.secret_key = os.urandom(24)
from markupsafe import Markup

def nl2br(value):
    return Markup(value.replace("\n","<br>\n"))


app.jinja_env.filters['nl2br'] = nl2br

# @app.route("/",methods=["GET","POST"])
# def index():
#     if "messages" not in session:
#         session["messages"] = []
#     if request.method=="POST":
#         user_input = request.form.get("query")
#         if user_input:
#             messages = session["messages"]
#             messages.append({"role":"user","content":user_input})
#             session['messages'] = messages
#             try:
#                 qa_chain = create_qa_chain()
#                 #response = qa_chain.invoke({"query":user_input})
#                 response = qa_chain.invoke(user_input)
#                 #result = response.get("result","No response")
#                 result = response
#                 messages.append({"role":"assistant","content":result})
#                 session['messages'] = messages

#             except Exception as e:
#                 return render_template("index.html", messages=session["messages"], error=f"Error:{str(e)}")
#         return redirect(url_for("index"))
#     return render_template("index.html",messages=session.get("messages",[]))
@app.route("/", methods=["GET", "POST"])
def index():
    if "messages" not in session:
        session["messages"] = []

    if request.method == "POST":
        user_input = request.form.get("query")

        if user_input:
            messages = session["messages"]
            messages.append({"role": "user", "content": user_input})

            qa_chain = create_qa_chain()
            response = qa_chain.invoke(user_input)

            messages.append({
                "role": "assistant",
                "content": response
            })

            session["messages"] = messages

        return redirect(url_for("index"))

    return render_template("index.html", messages=session["messages"])


@app.route("/clear",methods=["GET"])
def clear():
    session.pop("messages",None)
    return redirect(url_for("index"))


if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,use_reloader=False)

