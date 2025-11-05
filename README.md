# DataInsight Dashboard Demo - Playwright Python Framework

This project contains automated tests for the DataInsight Dashboard Demo using Playwright with Python and pytest.

## 🎯 Test Scenario

The test suite validates the following user journey:

1. **Login**: Navigate to DataInsight and login with credentials (`qauser` / `123`)
2. **New Flow**: Click on "New Flow" button
3. **Blank Flow**: Select "Blank Flow" option
4. **Data Services**: Click on "Data Services" to expand the section
5. **AI Services**: Click on "AI Services" to expand the section

## 📁 Project Structure

```
playwright-python-framework-Dashboard-Demo/
├── requirements.txt              # Python dependencies
├── README.md                    # Project documentation
├── pages/                       # Page Object Model
│   ├── __init__.py
│   └── Dashboard_Demo_page.py   # Main page object
└── tests/                       # Test files
    ├── test_Dashboard_Demo.py   # Main test suite
    ├── pytest.ini              # Pytest configuration
    └── conftest.py             # Pytest fixtures
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd playwright-python-framework-Dashboard-Demo
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**
   ```bash
   playwright install
   ```

### Running Tests

#### Run All Tests
```bash
pytest
```

#### Run Specific Test
```bash
pytest tests/test_Dashboard_Demo.py::TestDashboardDemo::test_complete_dashboard_flow
```

#### Run with HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

#### Run in Headless Mode
```bash
pytest --headed=False
```

#### Run with Verbose Output
```bash
pytest -v
```

## 🧪 Test Cases

### 1. Complete Dashboard Flow Test
- **Test**: `test_complete_dashboard_flow`
- **Description**: Executes the complete user journey from login to AI Services navigation
- **Markers**: `@pytest.mark.dashboard`

### 2. Login Functionality Test
- **Test**: `test_login_functionality`
- **Description**: Validates login functionality independently
- **Markers**: `@pytest.mark.login`

### 3. Flow Creation Test
- **Test**: `test_flow_creation`
- **Description**: Tests flow creation process
- **Markers**: `@pytest.mark.flow`

### 4. Services Navigation Test
- **Test**: `test_services_navigation`
- **Description**: Tests Data Services and AI Services navigation
- **Markers**: `@pytest.mark.dashboard`

## 🔧 Configuration

### Browser Settings
- **Browser**: Chromium
- **Viewport**: 1920x1080
- **Headless**: Configurable (default: False)
- **Slow Motion**: 1000ms for better visibility

### Timeouts
- **Default Timeout**: 30 seconds
- **Navigation Timeout**: 30 seconds

### Test Markers
- `smoke`: Smoke tests
- `regression`: Regression tests
- `dashboard`: Dashboard-related tests
- `login`: Login functionality tests
- `flow`: Flow creation tests

## 📊 Test Reports

Test reports are generated in HTML format and saved to the `reports/` directory:

- **Location**: `reports/report.html`
- **Format**: Self-contained HTML
- **Features**: Detailed test results, screenshots, and logs

## 🏗️ Page Object Model

The project follows the Page Object Model (POM) pattern:

### DashboardDemoPage Class
- **URL Management**: Base URL configuration
- **Locators**: All page element selectors
- **Actions**: User interaction methods
- **Verifications**: Assertion methods

### Key Methods
- `navigate_to_login()`: Navigate to login page
- `login(username, password)`: Perform login
- `click_new_flow()`: Click New Flow button
- `click_blank_flow()`: Click Blank Flow option
- `click_data_services()`: Expand Data Services
- `click_ai_services()`: Expand AI Services

## 🔍 Troubleshooting

### Common Issues

1. **Browser Installation**
   ```bash
   playwright install chromium
   ```

2. **Permission Issues**
   - Ensure proper file permissions
   - Run with appropriate user privileges

3. **Network Issues**
   - Check internet connectivity
   - Verify DataInsight URL accessibility

4. **Timeout Issues**
   - Increase timeout values in `conftest.py`
   - Check application performance

### Debug Mode
```bash
pytest --headed --slow-mo=2000 -v
```

## 📝 Notes

- Tests are designed to run against the live DataInsight environment
- Credentials are hardcoded for demo purposes (should be externalized in production)
- All interactions are logged for debugging purposes
- Screenshots are captured on test failures

## 🤝 Contributing

1. Follow the existing code structure
2. Add appropriate test markers
3. Update documentation for new features
4. Ensure all tests pass before submitting

## 📄 License

This project is for demonstration purposes only.
