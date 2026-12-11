*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser

*** Variables ***
${BOOK_DOI}          https://doi.org/10.1007/978-0-387-84858-7
${ARTICLE_DOI}       https://doi.org/10.1038/nature12373
${CONFERENCE_DOI}    https://doi.org/10.1145/3290605.3300233

*** Test Cases ***
Book DOI Lookup Fills Book Form
    New Page  ${HOME_URL}/book
    Fill Text  input[name="doi"]  ${BOOK_DOI}
    Click  button[name="action"][value="doi_lookup"]
    ${author}=  Get Attribute  input[name="author"]  value
    ${title}=  Get Attribute  input[name="title"]  value
    ${year}=  Get Attribute  input[name="year"]  value
    ${publisher}=  Get Attribute  input[name="publisher"]  value
    Should Contain  ${author}  Hastie, Trevor
    Should Be Equal  ${title}  The Elements of Statistical Learning
    Should Be Equal  ${year}  2009
    Should Be Equal  ${publisher}  Springer New York

Article DOI Lookup Fills Article Form
    New Page  ${HOME_URL}/article
    Fill Text  input[name="doi"]  ${ARTICLE_DOI}
    Click  button[name="action"][value="doi_lookup"]
    ${author}=  Get Attribute  input[name="author"]  value
    ${title}=  Get Attribute  input[name="title"]  value
    ${year}=  Get Attribute  input[name="year"]  value
    ${journal}=  Get Attribute  input[name="journal"]  value
    ${pages}=  Get Attribute  input[name="pages"]  value
    Should Contain  ${author}  Kucsko, G.
    Should Be Equal  ${title}  Nanometre-scale thermometry in a living cell
    Should Be Equal  ${year}  2013
    Should Be Equal  ${journal}  Nature
    Should Be Equal  ${pages}  54-58

Conference DOI Lookup Fills Conference Form
    New Page  ${HOME_URL}/inproceedings
    Fill Text  input[name="doi"]  ${CONFERENCE_DOI}
    Click  button[name="action"][value="doi_lookup"]
    ${author}=  Get Attribute  input[name="author"]  value
    ${title}=  Get Attribute  input[name="title"]  value
    ${year}=  Get Attribute  input[name="year"]  value
    ${series}=  Get Attribute  input[name="series"]  value
    ${pages}=  Get Attribute  input[name="pages"]  value
    Should Contain  ${author}  Amershi, Saleema
    Should Be Equal  ${title}  Guidelines for Human-AI Interaction
    Should Be Equal  ${year}  2019
    Should Be Equal  ${series}  Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems
    Should Be Equal  ${pages}  1-13
