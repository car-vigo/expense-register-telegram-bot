# Stage 1: Build the virtual environment and install dependencies
FROM python:3.11-slim as builder

# Define a build argument to control dev dependency installation
ARG DEV=false

WORKDIR /app

# Install poetry and configure it to create venv in project directory
RUN pip install --no-cache-dir poetry && poetry config virtualenvs.in-project true

# Copy the dependency files
COPY poetry.lock pyproject.toml ./

# Install dependencies based on the DEV argument
# --no-interaction and --no-ansi are good practices for CI/CD environments
# --no-root is used because we don't want to install the project itself in this stage
RUN if [ "$DEV" = "true" ]; then \
        echo "Installing all dependencies (including dev)" && \
        poetry install --no-interaction --no-ansi --no-root; \
    else \
        echo "Installing main dependencies only" && \
        poetry install --no-interaction --no-ansi --no-root --only main; \
    fi


# Stage 2: Create the final runtime image
FROM python:3.11-slim as runtime

WORKDIR /app

# Set python to be unbuffered, which is good practice for Docker
ENV PYTHONUNBUFFERED=1

# Copy the virtual environment from the builder stage
COPY --from=builder /app/.venv ./.venv

# Add the virtual environment to the PATH so the `python` command uses the one from the venv
ENV PATH="/app/.venv/bin:$PATH"

# Copy the application source code
COPY src/ ./src

# Set the PYTHONPATH to include the 'src' directory so that imports like 'from expense_register...' work correctly
ENV PYTHONPATH="${PYTHONPATH}:/app/src"

# Command to run the application
# This executes the main function in the main.py module within the expense_register package
CMD ["python", "-m", "expense_register.main"] 