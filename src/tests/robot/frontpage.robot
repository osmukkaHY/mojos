*** Settings ***
Library         String
Resource        resource.robot
Suite Setup     Create Frontpage Fixture
Suite Teardown  Close Browser
Test Setup      New Page    ${HOME_URL}

*** Test Cases ***
Only Categories With Results Have Headings
    ${heading_count}=    Get Element Count    h3
    ${books}=    Get Element Count    text=Lisätyt kirjat:
    ${articles}=    Get Element Count    text=Lisätyt artikkelit:
    ${conferences}=    Get Element Count    text=Lisätyt konferenssijulkaisut:
    Should Be Equal As Integers    ${heading_count}    1
    Should Be Equal As Integers    ${books}    1
    Should Be Equal As Integers    ${articles}    0
    Should Be Equal As Integers    ${conferences}    0

Search With No Results Hides All Category Headings
    Fill Text    input[name="user_search"]    ${RUN_ID}NoMatchingReference
    Click    form[action="/"] button[type="submit"]
    Check No Category Headings

Type Filter With No Results Hides All Category Headings
    Check Checkbox    input[name="reference_type"][value="article"]
    Click    form[action="/"] button[type="submit"]
    Check No Category Headings

*** Keywords ***
Check No Category Headings
    ${heading_count}=    Get Element Count    h3
    ${books}=    Get Element Count    text=Lisätyt kirjat:
    ${articles}=    Get Element Count    text=Lisätyt artikkelit:
    ${conferences}=    Get Element Count    text=Lisätyt konferenssijulkaisut:
    Should Be Equal As Integers    ${heading_count}    0
    Should Be Equal As Integers    ${books}    0
    Should Be Equal As Integers    ${articles}    0
    Should Be Equal As Integers    ${conferences}    0

Create Frontpage Fixture
    Open And Configure Browser
    ${run_id}=    Generate Random String    8    [LOWER]
    Set Suite Variable    \${RUN_ID}    ${run_id}
    New Page    ${HOME_URL}/book
    Fill Text    input[name="reference_name"]    FrontpageRef${run_id}
    Fill Text    input[name="author"]    FrontpageAuthor${run_id}
    Fill Text    input[name="title"]    FrontpageTitle${run_id}
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="publisher"]    FrontpagePublisher${run_id}
    Click    input[type="submit"]
    Get Text    text=FrontpageTitle${run_id}
