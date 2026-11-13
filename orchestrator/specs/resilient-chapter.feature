# Human-readable BDD examples. This file is not wired to a Gherkin runner.
# Automated behavioral counterparts: orchestrator/tests/test_chapter_state.py
# and orchestrator/tests/test_local_pdf_search.py.
Feature: Continue useful chapter work without pretending blockers are resolved

  Scenario: One blocked source does not stop independent work
    Given chapter step A is blocked by an unavailable source
    And chapter step B depends on step A
    And chapter step C has no unfinished dependency
    When the owner asks for the next work
    Then step C is ready
    And step B is deferred with step A identified
    And step A remains blocked

  Scenario: A completed-chapter review cannot be declared before its draft
    Given a review step depends on a chapter build step
    And the chapter build is not done
    When an owner tries to record the review as done
    Then the update is rejected
    And the original plan remains unchanged

  Scenario: A dependent step becomes ready after its prerequisite
    Given a review depends on a completed chapter build
    When the owner requests ready work
    Then the review is listed as ready
    But the review is not marked done merely because it is ready

  Scenario: A changed PDF is not silently trusted
    Given a local index contains a page from a permitted PDF
    And the PDF file changes after indexing
    When the owner searches that subject
    Then the result is marked stale
    And the owner checks the actual source before citing it

  Scenario: A low-text page is not claimed as indexed coverage
    Given a permitted PDF page has little extractable text
    When the owner indexes that PDF page
    Then the page is listed as low text for inspection or OCR
    And absence of a search result is not evidence that the subject is absent
