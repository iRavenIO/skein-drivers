FEATURE: Count the rows of a large JSON file

  SCENARIO: Main
    THEN index the data of data/big.json at data.item
      AS [indexed]
    RUN [Count part]
      AS [counted]

  SCENARIO OUTLINE: Count part
    THEN count the rows of {part}
      AS [batch]
    RETURN {batch.file}

    PER [part] IN {indexed.rows}
      IN BATCHES OF 10000
      STOP ON FAILURE
