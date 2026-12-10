import os, uuid
from flask import Flask, request, jsonify
from celery.result import AsyncResult
from celery_app import app as celery
from tasks import convert_pdf

api = Flask(__name__)
api.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB

UPLOAD_DIR = "/data/in"
OUTPUT_DIR = "/data/out"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


@api.post("/convert")
def convert():
    f = request.files["file"]
    job_id = str(uuid.uuid4())
    in_path = os.path.join(UPLOAD_DIR, f"{job_id}.pdf")
    out_path = os.path.join(OUTPUT_DIR, f"{job_id}.out")
    f.save(in_path)
    task = convert_pdf.delay(in_path, out_path)
    return jsonify({"job_id": task.id}), 202

@api.get("/jobs/<job_id>")
def status(job_id):
    res = AsyncResult(job_id, app=celery)
    return jsonify({"state": res.state,
                    "result": res.result if res.successful() else None})

