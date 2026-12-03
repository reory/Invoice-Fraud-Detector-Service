# 🤝 Thank you for Contributing to Invoice Fraud Detector Service

Thank you for your interest in contributing to Invoice Fraud Detector Service. Contributions of all sizes are welcome, including bug fixes, testing improvements, documentation updates, and new fraud detection features.

---

## 🛣️ How to Contribute

### 1. Fork the Repository

Create your own fork and clone it locally.

```bash
git clone <your-fork-url>
cd invoice_fraud_detector_service
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/amazing-feature
```

or

```bash
git checkout -b fix/bug-description
```

### 3. Install Dependencies

Install runtime dependencies:

```bash
uv sync
```

Install development dependencies:

```bash
uv sync --group dev
```

### 4. Make Your Changes

Please try to:

- Keep functions focused and readable.
- Add concise comments where helpful.
- Follow the existing project structure.
- Update documentation when behaviour changes.

### 5. Run Validation Checks

Run the test suite:

```bash
uv run pytest
```

Run type checking:

```bash
uvx ty check
```

Ensure all checks pass before opening a pull request.

### 6. Open a Pull Request

Please include:

- A clear description of the change.
- Why the change was made.
- Any screenshots if UI behaviour has changed.

---

## 🧪 Testing Guidelines

This project uses Pytest for automated testing.

Run all tests:

```bash
uv run pytest
```

Run coverage reporting:

```bash
uv run pytest
```

Contributions that add or improve tests are always appreciated.

---

## 📜 Code of Conduct

Please help keep the project welcoming and constructive.

- Be respectful and inclusive.
- Provide helpful feedback.
- Focus on the quality of the code, not the contributor.
- Keep discussions friendly and professional.

---

## 💡 Areas for Contribution

We are currently interested in improvements involving:

- Additional fraud detection scenarios.
- Explainable AI (SHAP) visualisations.
- Dashboard usability and accessibility.
- Test coverage improvements.
- Performance optimisation.
- Model monitoring and analytics.
- Documentation enhancements.

---

## ❤️ Thank You

Every contribution helps improve the project and is greatly appreciated.