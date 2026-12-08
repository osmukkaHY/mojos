*** Settings ***
Library         String
Resource        resource.robot
Suite Setup     Start Frontpage Test Suite
Suite Teardown  Close Browser
Test Setup      Open Frontpage

*** Test Cases ***
Only Categories With Results Have Headings
    Search For    ${BOOK_TITLE}
    ${heading_count}=    Get Element Count    h3
    ${books}=    Get Element Count    text=Lisätyt kirjat:
    ${articles}=    Get Element Count    text=Lisätyt artikkelit:
    ${conferences}=    Get Element Count    text=Lisätyt konferenssijulkaisut:
    Should Be Equal As Integers    ${heading_count}    1
    Should Be Equal As Integers    ${books}    1
    Should Be Equal As Integers    ${articles}    0
    Should Be Equal As Integers    ${conferences}    0

Search With No Results Hides All Category Headings
    Search For    ${RUN_ID}NoMatchingReference
    Check No Category Headings

Type Filter With No Results Hides All Category Headings
    Search For With Reference Types    ${BOOK_TITLE}    article
    Check No Category Headings

Resetting Search Filters Resets Search Bar
    Search For    something
    Click    text=Nollaa hakuehdot
    ${search_term}=    Get Property    id=user_search    value
    Should Be Equal    ${search_term}    ""

*** Keywords ***
Open Frontpage
    New Page    ${HOME_URL}

Start Frontpage Test Suite
    Open And Configure Browser
    ${run_id}=    Generate Random String    8    [LOWER]
    Set Suite Variable    \${RUN_ID}    ${run_id}
    Set Suite Variable    \${BOOK_TITLE}    FrontpageTitle${run_id}
    Create Frontpage Fixture

Create Frontpage Fixture
    New Page    ${HOME_URL}/book
    Fill Text    input[name="reference_name"]    FrontpageRef${RUN_ID}
    Fill Text    input[name="author"]    FrontpageAuthor${RUN_ID}
    Fill Text    input[name="title"]    ${BOOK_TITLE}
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="publisher"]    FrontpagePublisher${RUN_ID}
    Click    input[type="submit"]
    Get Text    text=${BOOK_TITLE}

Search For
    [Arguments]    ${query}
    Fill Text    input[name="user_search"]    ${query}
    Click    form[action="/"] button[type="submit"]

Search For With Reference Types
    [Arguments]    ${query}    @{reference_types}
    Fill Text    input[name="user_search"]    ${query}
    FOR    ${reference_type}    IN    @{reference_types}
        Check Checkbox    input[name="reference_type"][value="${reference_type}"]
    END
    Click    form[action="/"] button[type="submit"]

Check No Category Headings
    ${heading_count}=    Get Element Count    h3
    ${books}=    Get Element Count    text=Lisätyt kirjat:
    ${articles}=    Get Element Count    text=Lisätyt artikkelit:
    ${conferences}=    Get Element Count    text=Lisätyt konferenssijulkaisut:
    Should Be Equal As Integers    ${heading_count}    0
    Should Be Equal As Integers    ${books}    0
    Should Be Equal As Integers    ${articles}    0
    Should Be Equal As Integers    ${conferences}    0
