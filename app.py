from flask import Flask, render_template, request
from text_segmenter import segment_text
from prompt_engine import enhance_prompt
from image_generator import generate_image

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():

    storyboard = []

    if request.method == "POST":

        text = request.form["story"]
        style = request.form["style"]

        scenes = segment_text(text)

        for i, scene in enumerate(scenes):

            prompt = enhance_prompt(scene, style)

            image_path = generate_image(prompt, i)

            image_name = None
            if image_path:
                image_name = image_path.split("/")[-1]

            storyboard.append({
                "scene": scene,
                "image": image_name
            })

    return render_template("index.html", storyboard=storyboard)

if __name__ == "__main__":
    app.run(debug=True)