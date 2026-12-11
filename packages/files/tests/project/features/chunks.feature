FEATURE: Hash a large file in chunks

  SCENARIO: Main
    RUN [Hash piece]
      AS [hashed]

  SCENARIO OUTLINE: Hash piece
    THEN hash the bytes of {piece}
      AS [part]
    RETURN {part.hash}

    PER [piece] IN {input.video}
      IN CHUNKS OF 4 MB
      STOP ON FAILURE
