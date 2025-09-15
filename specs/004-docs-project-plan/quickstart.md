# Quickstart for YouTubeLM

## Backend (Flask)

1. **Navigate to the backend directory**:
   ```bash
   cd app/back_end
   ```

2. **Create and activate a virtual environment**:
   ```bash
   # For macOS/Linux
   python3 -m venv venv
   source venv/bin/activate

   # For Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**:
   ```bash
   python main.py
   ```
   The backend will be running at `http://localhost:8080`.

## Frontend (Next.js)

1. **Navigate to the frontend directory**:
   ```bash
   cd app/front_end
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   ```
   The frontend will be running at `http://localhost:3000`.
