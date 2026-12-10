import time
from celery_app import app

@app.task(bind=True, name="tasks.convert_pdf",
          autoretry_for=(Exception,), retry_backoff=True,
          retry_kwargs={"max_retries": 3})
def convert_pdf(self, input_path, output_path):
    # Replace with your real conversion
    time.sleep(10)
    return {"output": output_path}

