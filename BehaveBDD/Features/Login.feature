Feature: OrangeHRM logo
  Scenario: Logo present on OrangeHRM home page
    Given Launch home page
    When open orange hrm homepage
    Then verify logo is present
    And close the browser