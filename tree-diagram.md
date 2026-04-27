# Tree Diagram — Daily Reflection Tree

```mermaid
flowchart TD
    START([START - Warm opening]) --> A1_OPEN

    A1_OPEN[Q: Today weather report?\nSunny / Cloudy / Stormy / Foggy]
    A1_OPEN --> A1_D_OPEN{Decision}

    A1_D_OPEN -->|Sunny or Cloudy| A1_Q_AGENCY_HIGH
    A1_D_OPEN -->|Stormy or Foggy| A1_Q_AGENCY_LOW

    A1_Q_AGENCY_HIGH[Q: What made it go well?\nPrepared / Adapted / Lucky / Someone else]
    A1_Q_AGENCY_LOW[Q: First instinct when difficult?\nControl / Wait / Push / Stuck]

    A1_Q_AGENCY_HIGH --> A1_D_AGENCY_HIGH{Decision}
    A1_D_AGENCY_HIGH -->|Prepared or Adapted| A1_Q_CHOICE
    A1_D_AGENCY_HIGH -->|Lucky or Someone else| A1_Q_CREDIT

    A1_Q_AGENCY_LOW --> A1_D_AGENCY_LOW{Decision}
    A1_D_AGENCY_LOW -->|Control| A1_Q_CHOICE
    A1_D_AGENCY_LOW -->|Wait / Push / Stuck| A1_Q_STUCK

    A1_Q_CHOICE[Q: Deliberate choice you made\nsignal: axis1 internal]
    A1_Q_CREDIT[Q: How much did you shape today?\nsignal: axis1 external]
    A1_Q_STUCK[Q: What does stuck feel like?\nsignal: axis1 external]

    A1_Q_CHOICE --> A1_D_FINAL
    A1_Q_CREDIT --> A1_D_FINAL
    A1_Q_STUCK --> A1_D_FINAL

    A1_D_FINAL{Route on axis1 dominant}
    A1_D_FINAL -->|internal| A1_R_INTERNAL[Reflection: You stayed in the drivers seat]
    A1_D_FINAL -->|external| A1_R_EXTERNAL[Reflection: Somewhere today you made one call]

    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2

    BRIDGE_1_2([Bridge: Now lets look at what you gave])
    BRIDGE_1_2 --> A2_OPEN

    A2_OPEN[Q: First thought after an interaction?\nHelp them / Appreciate me / My followups / Impression]
    A2_OPEN --> A2_D_OPEN{Decision}

    A2_D_OPEN -->|Help them| A2_Q_CONTRIBUTION
    A2_D_OPEN -->|Others| A2_Q_ENTITLEMENT

    A2_Q_CONTRIBUTION[Q: Did you go outside your lane?\nsignal: axis2 contribution]
    A2_Q_ENTITLEMENT[Q: Were you fairly recognised?]

    A2_Q_ENTITLEMENT --> A2_D_ENTITLEMENT{Decision}
    A2_D_ENTITLEMENT -->|Didnt think about it| A2_Q_DISCRETIONARY
    A2_D_ENTITLEMENT -->|Felt overlooked| A2_Q_FAIRNESS

    A2_Q_DISCRETIONARY[Q: When you could do minimum what did you do?\nsignal: axis2 contribution]
    A2_Q_FAIRNESS[Q: When overlooked where did your mind go?\nsignal: axis2 entitlement]

    A2_Q_CONTRIBUTION --> A2_D_FINAL
    A2_Q_DISCRETIONARY --> A2_D_FINAL
    A2_Q_FAIRNESS --> A2_D_FINAL

    A2_D_FINAL{Route on axis2 dominant}
    A2_D_FINAL -->|contribution| A2_R_CONTRIBUTION[Reflection: You were giving today]
    A2_D_FINAL -->|entitlement| A2_R_ENTITLEMENT[Reflection: What did you give apart from recognition?]

    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    BRIDGE_2_3([Bridge: How wide was your circle today?])
    BRIDGE_2_3 --> A3_OPEN

    A3_OPEN[Q: Who was in the picture with your biggest challenge?\nJust me / One person / Team / Customer]
    A3_OPEN --> A3_D_OPEN{Decision}

    A3_D_OPEN -->|Just me or One person| A3_Q_SELF
    A3_D_OPEN -->|Team or Customer| A3_Q_OTHER

    A3_Q_SELF[Q: Did you see it from someone elses angle?]
    A3_Q_OTHER[Q: Did you put their needs above your comfort?]

    A3_Q_SELF --> A3_D_SELF{Decision}
    A3_D_SELF -->|Yes tried| A3_Q_PERSPECTIVE
    A3_D_SELF -->|Not really| A3_Q_ZOOM

    A3_Q_OTHER --> A3_D_OTHER{Decision}
    A3_D_OTHER -->|Yes or Wanted to| A3_Q_PERSPECTIVE
    A3_D_OTHER -->|Still focused on me| A3_Q_ZOOM

    A3_Q_PERSPECTIVE[Q: What shifted when you imagined their view?\nsignal: axis3 altrocentric]
    A3_Q_ZOOM[Q: What would they say about your impact?\nsignal: axis3 selfcentric]

    A3_Q_PERSPECTIVE --> A3_D_FINAL
    A3_Q_ZOOM --> A3_D_FINAL

    A3_D_FINAL{Route on axis3 dominant}
    A3_D_FINAL -->|altrocentric| A3_R_ALTROCENTRIC[Reflection: You zoomed out. Thats rare.]
    A3_D_FINAL -->|selfcentric| A3_R_SELFCENTRIC[Reflection: Narrow frames are exhausting.]

    A3_R_ALTROCENTRIC --> SUMMARY
    A3_R_SELFCENTRIC --> SUMMARY

    SUMMARY([SUMMARY - Interpolates all axis results]) --> END([END - See you tomorrow])
```
