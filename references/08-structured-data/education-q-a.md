# Education Q&A (flashcards)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Education Q&A (flashcards)
- Flashcard pages (Quiz markup) or single Q&A pages (QAPage). Education-related queries; English all regions; Portuguese (Brazil); Spanish (Mexico); Vietnamese (Vietnam).
- Technical: most detailed leaf page; only pages with questions; eduQuestionType must be "Flashcard"; questions visible on page (not only in file/PDF); single question + user answers → QAPage.
- Content: follow Q&A content guidelines; education-related; ≥1 Q&A pair with answer relevant; you're responsible for accuracy (inaccurate content → feature eligibility lost).
- Quiz: hasPart (Question, repeat), about (Thing; name), educationalAlignment (AlignmentObject alignmentType educationalSubject / educationalLevel; targetName). Question: acceptedAnswer (one Answer with text), eduQuestionType "Flashcard", text.
