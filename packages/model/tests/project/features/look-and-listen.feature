FEATURE: Look and listen

  SCENARIO: Main
    WHEN describe the image {input.photo}
      AS [described]
    WHEN transcribe {input.call}
      AS [heard]
