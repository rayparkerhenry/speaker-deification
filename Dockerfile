# FROM python:3.11
FROM python:3.11-slim-bookworm

# Set up a working directory
WORKDIR /main

# Copy just the requirements into the working directory so it gets cached by itself
COPY ./ner_model /main/ner_model
COPY ./static /main/static
COPY ./.env /main/.env
COPY ./azure_fast_stt.py /main/azure_fast_stt.py
COPY ./extract_names.py /main/extract_names.py
COPY ./transcript_utils.py /main/transcript_utils.py

COPY ./requirements.txt /main/requirements.txt
# Install the dependencies from the requirements file
RUN pip install --no-cache-dir --upgrade -r /main/requirements.txt

COPY ./app.py /main/app.py

# Tell uvicorn to start spin up our code, which will be running inside the container now
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "80"]