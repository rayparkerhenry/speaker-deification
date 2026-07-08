# Azure Speaker PoC

## Quickstart

### Step 1: Create a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Install the python dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download the NER model from Huggingface
```bash
python3 download_ner_model.py
```

### Step 4: Set environment variables
#### Option 1: Save the environment variables in the shell
```bash
export SPEECH_KEY=<your_speech_key>
export SPEECH_REGION=<your_speech_region>
```

#### Option 2: Save the environment variables in a .env file
```bash
SPEECH_KEY=<your_speech_key>
SPEECH_REGION=<your_speech_region>
```

### Step 5: Run the application
#### Option 1: Run the application locally
```bash
python app.py
```

#### Option 2: Run the application using uvicorn
```bash
uvicorn app:app --host 0.0.0.0 --port 80
```

## Docker Deployment

### Step 1: Build the Docker image with the Dockerfile
```bash
docker build -t poc:v1 .
```

### Step 2: Run the app from Docker container in local
```bash
docker run --name poc_v1 -p 80:80 poc:v1
```

### Step 3: Login in Azure Container Registry
```bash
docker login YOUR_DOCKER_REGISTRY
```
- This will prompt you for your Registry credentials

### Step 4: Re-tag the Docker image as per your registry
```bash
docker image tag poc:v1 YOUR_DOCKER_REGISTRY/poc:v1
```

### Step 5: Push the Docker image to a registry
```bash
docker image push YOUR_DOCKER_REGISTRY/poc:v1
```