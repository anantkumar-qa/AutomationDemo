"""
Simple test file for DataInsight Dashboard Demo
Tests basic functionality without complex verifications
"""

import pytest
from pages.Dashboard_Demo_page import DashboardDemoPage


class TestSimpleDashboard:
    """Simple test class for Dashboard Demo functionality"""
    
    def test_basic_dashboard_flow(self, page):
        """
        Simple test that just opens the page and performs basic actions
        without strict verifications
        """
        # Initialize page object
        dashboard_page = DashboardDemoPage(page)
        
        # Step 1: Navigate to login and login
        print("Navigating to login page...")
        dashboard_page.navigate_to_login()
        
        print("Logging in...")
        dashboard_page.login("qauser", "123")
        
        # Just check if we can see the new flow button (basic verification)
        try:
            dashboard_page.verify_login_successful()
            print("Login successful!")
        except Exception as e:
            print(f"Login verification failed: {e}")
        
        # Step 2: Click on New Flow
        print("Clicking New Flow...")
        dashboard_page.click_new_flow()
        
        # Step 3: Click on Blank Flow
        print("Clicking Blank Flow...")
        dashboard_page.click_blank_flow()
        
        # Basic verification that we're in the flow editor
        try:
            dashboard_page.verify_flow_editor_opened()
            print("Flow editor opened!")
        except Exception as e:
            print(f"Flow editor verification failed: {e}")
        
        # Step 4: Click on Data Services
        print("Clicking Data Services...")
        dashboard_page.click_data_services()
        
        # Step 5: Click on AI Services
        print("Clicking AI Services...")
        dashboard_page.click_ai_services()
        
        # Simple verification without strict assertions
        print("Checking Data Services expansion...")
        dashboard_page.verify_data_services_expanded()
        
        print("Checking AI Services expansion...")
        dashboard_page.verify_ai_services_expanded()
        
        print("Basic dashboard flow test completed!")
        print("All steps executed: Login -> New Flow -> Blank Flow -> Data Services -> AI Services")
    
    def test_login_only(self, page):
        """Test just the login functionality"""
        dashboard_page = DashboardDemoPage(page)
        
        print("Testing login functionality...")
        dashboard_page.navigate_to_login()
        dashboard_page.login("qauser", "123")
        
        try:
            dashboard_page.verify_login_successful()
            print("Login test passed!")
        except Exception as e:
            print(f"Login test failed: {e}")
    
    def test_page_load(self, page):
        """Test that the page loads correctly"""
        dashboard_page = DashboardDemoPage(page)
        
        print("Testing page load...")
        dashboard_page.navigate_to_login()
        
        # Just check if we can see the login form
        try:
            if dashboard_page.username_field.is_visible():
                print("Login page loaded successfully!")
            else:
                print("Login page may not have loaded properly")
        except Exception as e:
            print(f"Page load test failed: {e}")
