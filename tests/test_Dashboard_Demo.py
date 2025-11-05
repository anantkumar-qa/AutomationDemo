"""
Test file for DataInsight Dashboard Demo
Tests the complete user journey from login to flow editor navigation
"""

import pytest
from pages.Dashboard_Demo_page import DashboardDemoPage


class TestDashboardDemo:
    """Test class for Dashboard Demo functionality"""
    def _safe_print(self, text: str):
        try:
            print(text)
        except UnicodeEncodeError:
            print(text.encode('ascii', 'ignore').decode())
    
    def test_complete_dashboard_flow(self, page):
        """
        Test the complete dashboard flow:
        1. Login with credentials
        2. Click New Flow
        3. Click Blank Flow
        4. Click Data Services
        5. Click AI Services
        """
        # Initialize page object
        dashboard_page = DashboardDemoPage(page)
        
        # Step 1: Navigate to login and login
        dashboard_page.navigate_to_login()
        dashboard_page.login("qauser", "123")
        dashboard_page.verify_login_successful()
        
        # Step 2: Click on New Flow
        dashboard_page.click_new_flow()
        
        # Step 3: Click on Blank Flow
        dashboard_page.click_blank_flow()
        dashboard_page.verify_flow_editor_opened()
        
        # Step 4: Click on Data Services
        dashboard_page.click_data_services()
        dashboard_page.verify_data_services_expanded()
        
        # Step 5: Click on AI Services
        dashboard_page.click_ai_services()
        dashboard_page.verify_ai_services_expanded()
        
        # Verify the scenario is completed successfully
        self._safe_print("Dashboard Demo test completed successfully!")
        self._safe_print("All steps executed: Login -> New Flow -> Blank Flow -> Data Services -> AI Services")
    
    def test_login_functionality(self, page):
        """Test login functionality separately"""
        dashboard_page = DashboardDemoPage(page)
        
        dashboard_page.navigate_to_login()
        dashboard_page.login("qauser", "123")
        dashboard_page.verify_login_successful()
        
        self._safe_print("Login test completed successfully!")
    
    def test_flow_creation(self, page):
        """Test flow creation functionality"""
        dashboard_page = DashboardDemoPage(page)
        
        # Login first
        dashboard_page.navigate_to_login()
        dashboard_page.login("qauser", "123")
        dashboard_page.verify_login_successful()
        
        # Create new flow
        dashboard_page.click_new_flow()
        dashboard_page.click_blank_flow()
        dashboard_page.verify_flow_editor_opened()
        
        self._safe_print("Flow creation test completed successfully!")
    
    def test_services_navigation(self, page):
        """Test services navigation functionality"""
        dashboard_page = DashboardDemoPage(page)
        
        # Login and create flow first
        dashboard_page.navigate_to_login()
        dashboard_page.login("qauser", "123")
        dashboard_page.verify_login_successful()
        dashboard_page.click_new_flow()
        dashboard_page.click_blank_flow()
        dashboard_page.verify_flow_editor_opened()
        
        # Test Data Services
        dashboard_page.click_data_services()
        dashboard_page.verify_data_services_expanded()
        
        # Test AI Services
        dashboard_page.click_ai_services()
        dashboard_page.verify_ai_services_expanded()
        
        self._safe_print("Services navigation test completed successfully!")
