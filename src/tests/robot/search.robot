*** Settings ***
Library         String
Resource  resource.robot
Suite Setup     Start Search Test Suite
Suite Teardown  Close Browser
Test Setup      Open Search Page

# Hyväksymiskriteerit:
# Etusivulla voi hakea viitteitä hakusanalla, käyttämällä hakukenttää ja painiketta.
# Haku kattaa kirjat, artikkelit ja konferenssijulkaisut. Se etsii sovituista kentistä: viiteavain, otsikko, tekijä sekä julkaisijakohtainen kenttä (kustantaja, lehti tai sarja).
# Haku löytää myös osittaiset osumat eikä riipu kirjainkoosta.
# Näytetään vain hakua vastaavat viitteet; jos haulla ei löydy osumia, ei näytetä viitteitä.
# Tyhjällä haulla näytetään kaikki viitteet.
# Hakua voi rajata myös viitetyypin mukaan ruksimalla 
# jos viitetyyppi on valittu, hakusanalla haku palauttaa tulokset vain valitusta viitetyypistä
# jos viitetyyppiä ei ole valittu, näytetään kaikki viitteet 
# jos viitetyyppejä on valittu useampi, näytetään kaikki valitut viitetyypit 
# jos viitetyyppejä on valittu useampi, hakusanalla haku palauttaa tulokset kaikista valituista viitetyypeistä 

*** Test Cases ***
Search Field Is Visible
    Get Text    label[for="user_search"]
    Get Text    form[action="/"] button[type="submit"]

Search Finds Book By Partial Case Insensitive Title
    ${results}=    Search For    ocean
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Finds Reference By Name
    ${results}=    Search For    ${BOOK_REFERENCE}
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Finds Reference By Author
    ${results}=    Search For    ${ARTICLE_AUTHOR}
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Finds Book By Publisher
    ${results}=    Search For    ${BOOK_PUBLISHER}
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Finds Article By Journal
    ${results}=    Search For    ${ARTICLE_JOURNAL}
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Finds Conference Publication By Series
    ${results}=    Search For    ${CONFERENCE_SERIES}
    Should Contain    ${results}    ${CONFERENCE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}

Search Trims Surrounding Whitespace
    ${results}=    Search For    ${SPACE}${SPACE}${BOOK_TITLE}${SPACE}${SPACE}
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Empty Search Shows All References
    ${results}=    Search For    ${EMPTY}
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Contain    ${results}    ${CONFERENCE_TITLE}

Book Type Filter Without Text Shows Only Books
    ${results}=    Search For With Reference Types    ${EMPTY}    book
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Article Type Filter Without Text Shows Only Articles
    ${results}=    Search For With Reference Types    ${EMPTY}    article
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Conference Type Filter Without Text Shows Only Conferences
    ${results}=    Search For With Reference Types    ${EMPTY}    inproceedings
    Should Contain    ${results}    ${CONFERENCE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}

Book Type Filter With Text Shows Only Books
    ${results}=    Search For With Reference Types    ${RUN_ID}    book
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Article Type Filter With Text Shows Only Articles
    ${results}=    Search For With Reference Types    ${RUN_ID}    article
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Conference Type Filter With Text Shows Only Conferencs
    ${results}=    Search For With Reference Types    ${RUN_ID}    inproceedings
    Should Contain    ${results}    ${CONFERENCE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}

Multiple Type Filters Without Text Show Selected Types
    ${results}=    Search For With Reference Types    ${EMPTY}    book    article
    Should Contain    ${results}    ${BOOK_TITLE}
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Multiple Type Filters With Text Show Selected Types
    ${results}=    Search For With Reference Types    ${RUN_ID}    article    inproceedings
    Should Contain    ${results}    ${ARTICLE_TITLE}
    Should Contain    ${results}    ${CONFERENCE_TITLE}
    Should Not Contain    ${results}    ${BOOK_TITLE}

Search With No Matches Shows No References
    ${results}=    Search For    ${RUN_ID}NoSuchRecord
    Should Not Contain    ${results}    ${BOOK_TITLE}
    Should Not Contain    ${results}    ${ARTICLE_TITLE}
    Should Not Contain    ${results}    ${CONFERENCE_TITLE}

Search Preserves The Entered Query
    ${query}=    Set Variable    ${BOOK_TITLE}
    Search For    ${query}
    ${value}=    Get Attribute    input[name="user_search"]    value
    Should Be Equal    ${value}    ${query}

*** Keywords ***
Open Search Page
    New Page    ${HOME_URL}

Start Search Test Suite
    Open And Configure Browser
    ${run_id}=    Generate Random String    8    [LOWER]
    Set Suite Variable    \${RUN_ID}    ${run_id}
    Set Suite Variable    \${BOOK_REFERENCE}    BookRef${run_id}
    Set Suite Variable    \${BOOK_AUTHOR}    BookAuthor${run_id}
    Set Suite Variable    \${BOOK_TITLE}    Ocean${run_id}Research
    Set Suite Variable    \${BOOK_PUBLISHER}    Publisher${run_id}
    Set Suite Variable    \${ARTICLE_REFERENCE}    ArticleRef${run_id}
    Set Suite Variable    \${ARTICLE_AUTHOR}    ArticleAuthor${run_id}
    Set Suite Variable    \${ARTICLE_TITLE}    ArticleTitle${run_id}
    Set Suite Variable    \${ARTICLE_JOURNAL}    Journal${run_id}
    Set Suite Variable    \${CONFERENCE_REFERENCE}    ConferenceRef${run_id}
    Set Suite Variable    \${CONFERENCE_AUTHOR}    ConferenceAuthor${run_id}
    Set Suite Variable    \${CONFERENCE_TITLE}    ConferenceTitle${run_id}
    Set Suite Variable    \${CONFERENCE_SERIES}    Series${run_id}
    Create Search Fixtures

Create Search Fixtures
    New Page    ${HOME_URL}/book
    Fill Text    input[name="reference_name"]    ${BOOK_REFERENCE}
    Fill Text    input[name="author"]    ${BOOK_AUTHOR}
    Fill Text    input[name="title"]    ${BOOK_TITLE}
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="publisher"]    ${BOOK_PUBLISHER}
    Click    input[type="submit"]
    Get Text    text=${BOOK_TITLE}

    New Page    ${HOME_URL}/article
    Fill Text    input[name="reference_name"]    ${ARTICLE_REFERENCE}
    Fill Text    input[name="author"]    ${ARTICLE_AUTHOR}
    Fill Text    input[name="title"]    ${ARTICLE_TITLE}
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="journal"]    ${ARTICLE_JOURNAL}
    Fill Text    input[name="pages"]    1-2
    Click    input[type="submit"]
    Get Text    text=${ARTICLE_TITLE}

    New Page    ${HOME_URL}/inproceedings
    Fill Text    input[name="reference_name"]    ${CONFERENCE_REFERENCE}
    Fill Text    input[name="author"]    ${CONFERENCE_AUTHOR}
    Fill Text    input[name="title"]    ${CONFERENCE_TITLE}
    Fill Text    input[name="year"]    2026
    Fill Text    input[name="series"]    ${CONFERENCE_SERIES}
    Fill Text    input[name="pages"]    1-2
    Click    input[type="submit"]
    Get Text    text=${CONFERENCE_TITLE}

Search For
    [Arguments]    ${query}
    Fill Text    input[name="user_search"]    ${query}
    Click    form[action="/"] button[type="submit"]
    ${results}=    Get Text    body
    RETURN    ${results}

Search For With Reference Types
    [Arguments]    ${query}    @{reference_types}
    Fill Text    input[name="user_search"]    ${query}
    FOR    ${reference_type}    IN    @{reference_types}
        Check Checkbox    input[name="reference_type"][value="${reference_type}"]
    END
    Click    form[action="/"] button[type="submit"]
    ${results}=    Get Text    body
    RETURN    ${results}
