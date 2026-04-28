# Fast-Jwt

### 1. Install deps
pip install -r requirements-dev.txt

### 2. Run directly
python main.py

### 3. Or with uvicorn (dev mode)
uvicorn main:app --reload --log-config log_config.yaml

### 4. Or with Docker
make build && make up