FEATURE: Answer questions from the documents

  SCENARIO: Main
    GIVEN the documents {input.docs}
      AS [indexed]
    RUN [Retrieve]
      AS [answers]

  SCENARIO OUTLINE: Retrieve
    GIVEN the 3 passages about {question.question} from {indexed.index}
      AS [found]
    RETURN {found.best}

    PER [question] IN {input.questions}
      STOP ON FAILURE
