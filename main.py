import datetime

# --- Conceptual Shared Library/Configuration (packages/shared-utils) ---
# In a real monorepo, this would be a separate package like `packages/shared-utils`
# All projects would depend on and import from this shared package.

SHARED_CONFIG = {
    "APP_NAME": "Monorepo Demo",
    "VERSION": "1.0.0",
    "LOG_LEVEL": "INFO"
}

def get_current_timestamp():
    """Returns the current UTC timestamp."""
    return datetime.datetime.utcnow().isoformat() + "Z"

def log_message(component, message, level=SHARED_CONFIG["LOG_LEVEL"]):
    """
    A shared logging utility.
    Ensures consistent logging format across all applications in the monorepo.
    """
    timestamp = get_current_timestamp()
    print(f"[{timestamp}] [{level}] [{component}] {message}")

# --- Conceptual Backend Application (apps/backend-api) ---
# In a real monorepo, this would be a separate project/directory like `apps/backend-api`
# It would import shared utilities from `packages/shared-utils`.

def process_data(data_id):
    """Simulates a backend operation."""
    log_message("BackendAPI", f"Processing data for ID: {data_id}", "INFO") # Using shared logger
    # Imagine complex data processing here
    result = f"Data {data_id} processed successfully."
    log_message("BackendAPI", f"Operation complete for ID: {data_id}", "DEBUG")
    return result

# --- Conceptual Frontend Application (apps/frontend-web) ---
# In a real monorepo, this would be a separate project/directory like `apps/frontend-web`
# It would also import shared utilities from `packages/shared-utils`.

def display_user_greeting(username):
    """Simulates a frontend display operation."""
    log_message("FrontendWeb", f"Displaying greeting for user: {username}", "INFO") # Using shared logger
    # Imagine rendering UI components here
    greeting_message = f"Welcome, {username}! You are using {SHARED_CONFIG['APP_NAME']} v{SHARED_CONFIG['VERSION']}." # Using shared config
    log_message("FrontendWeb", f"Greeting generated: '{greeting_message}'", "DEBUG")
    print(f"\n--- Frontend Display ---\n{greeting_message}\n------------------------\n")

# --- Main Monorepo Entry Point (simulating a build/run script) ---
# This part orchestrates the execution of different conceptual applications,
# demonstrating how they coexist and share resources within a single "repository."

if __name__ == "__main__":
    log_message("Monorepo Orchestrator", "Starting Monorepo Demo...", "INFO")

    # Run backend application logic
    log_message("Monorepo Orchestrator", "Invoking Backend API...", "INFO")
    backend_result = process_data("USER_123")
    log_message("Monorepo Orchestrator", f"Backend returned: {backend_result}", "INFO")

    # Run frontend application logic
    log_message("Monorepo Orchestrator", "Invoking Frontend Web...", "INFO")
    display_user_greeting("Alice")

    log_message("Monorepo Orchestrator", "Monorepo Demo Finished.", "INFO")
