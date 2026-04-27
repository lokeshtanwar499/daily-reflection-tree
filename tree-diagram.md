# Tree Diagram — Daily Reflection Tree

```mermaid
flowchart TD
    START([START\nWarm opening]) --> A1_OPEN

    A1_OPEN[/"Q: Today's weather report?\n[Sunny/Cloudy/Stormy/Foggy]"/]
    A1_OPEN --> A1_D_OPEN{Decision}

    A1_D_OPEN -->|Sunny or Cloudy| A1_Q_AGENCY_HIGH
    A1_D_OPEN -->|Stormy or Foggy| A1_Q_AGENCY_LOW

    A1_Q_AGENCY_HIGH[/"Q: What made it go well?\n[Prepared/Adapted/Lucky/Someone else]"/]
    A1_Q_AGENCY_LOW[/"Q: First instinct when difficult?\n[Control/Wait/Push/Stuck]"/]

    A1_Q_AGENCY_HIGH --> A1_D_AGENCY_HIGH{Decision}
    A1_D_AGENCY_HIGH -->|Prepared or Adapted| A1_Q_CHOICE
    A1_D_AGENCY_HIGH -->|Lucky or Someone else| A1_Q_CREDIT

    A1_Q_AGENCY_LOW --> A1_D_AGENCY_LOW{Decision}
    A1_D_AGENCY_LOW -->|Control| A1_Q_CHOICE
    A1_D_AGENCY_LOW -->|Wait/Push/Stuck| A1_Q_STUCK

    A1_Q_CHOICE[/"Q: Deliberate choice you made\n[Response/Direction/Speak up/Keep going]"\n🏷️ signal: axis1:internal]
    A1_Q_CREDIT[/"Q: How much did you shape today?\n[Mostly me/Half/Mostly circumstances/Unclear]"\n🏷️ signal: axis1:external]
    A1_Q_STUCK[/"Q: What does stuck feel like?\n[Wait for direction/System against me/Effort pointless/Fear of judgement]"\n🏷️ signal: axis1:external]

    A1_Q_CHOICE --> A1_D_FINAL
    A1_Q_CREDIT --> A1_D_FINAL
    A1_Q_STUCK --> A1_D_FINAL

    A1_D_FINAL{Route on\naxis1.dominant}
    A1_D_FINAL -->|internal| A1_R_INTERNAL[📌 Reflection: You stayed in the driver's seat.]
    A1_D_FINAL -->|external| A1_R_EXTERNAL[📌 Reflection: Somewhere in today, you made one call.]

    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2

    BRIDGE_1_2([Bridge: Now let's look at what you gave.])
    BRIDGE_1_2 --> A2_OPEN

    %% AXIS 2
    A2_OPEN[/"Q: First thought after an interaction?\n[Help them/Did they appreciate me/My follow-ups/Did I come across OK]"/]
    A2_OPEN --> A2_D_OPEN{Decision}

    A2_D_OPEN -->|Help them| A2_Q_CONTRIBUTION
    A2_D_OPEN -->|Appreciation/Self/Impression| A2_Q_ENTITLEMENT

    A2_Q_CONTRIBUTION[/"Q: Did you go outside your lane?\n[Yes/Noticed but didn't/Within role/Unsure]"\n🏷️ signal: axis2:contribution]
    A2_Q_ENTITLEMENT[/"Q: Were you fairly recognised?\n[Didn't think about it/Felt unnoticed/Expected feedback/Credit went elsewhere]"/]

    A2_Q_ENTITLEMENT --> A2_D_ENTITLEMENT{Decision}
    A2_D_ENTITLEMENT -->|Didn't think about it| A2_Q_DISCRETIONARY
    A2_D_ENTITLEMENT -->|Unnoticed/Expected/Credit stolen| A2_Q_FAIRNESS

    A2_Q_DISCRETIONARY[/"Q: When you could do minimum, what did you do?\n[A little more/Exactly required/Less/Well beyond]"\n🏷️ signal: axis2:contribution]
    A2_Q_FAIRNESS[/"Q: When overlooked, where did your mind go?\n[Speak up/Pull back/Resentment/Let it go]"\n🏷️ signal: axis2:entitlement]

    A2_Q_CONTRIBUTION --> A2_D_FINAL
    A2_Q_DISCRETIONARY --> A2_D_FINAL
    A2_Q_FAIRNESS --> A2_D_FINAL

    A2_D_FINAL{Route on\naxis2.dominant}
    A2_D_FINAL -->|contribution| A2_R_CONTRIBUTION[📌 Reflection: You were giving today.]
    A2_D_FINAL -->|entitlement| A2_R_ENTITLEMENT[📌 Reflection: What did you actually give, apart from whether anyone noticed?]

    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    BRIDGE_2_3([Bridge: How wide was your circle today?])
    BRIDGE_2_3 --> A3_OPEN

    %% AXIS 3
    A3_OPEN[/"Q: Who was in the picture with your biggest challenge?\n[Just me/One person I needed/My team/Outside team or customer]"/]
    A3_OPEN --> A3_D_OPEN{Decision}

    A3_D_OPEN -->|Just me/One person needed| A3_Q_SELF
    A3_D_OPEN -->|Team or outside| A3_Q_OTHER

    A3_Q_SELF[/"Q: Did you see the situation from someone else's angle?\n[Yes tried/Briefly/Not really/No one else involved]"/]
    A3_Q_OTHER[/"Q: Did you put their needs above your comfort?\n[Yes real trade-off/Wanted to but didn't/Still focused on me/Not sure]"/]

    A3_Q_SELF --> A3_D_SELF{Decision}
    A3_D_SELF -->|Yes tried| A3_Q_PERSPECTIVE
    A3_D_SELF -->|Briefly/Not really/No one| A3_Q_ZOOM

    A3_Q_OTHER --> A3_D_OTHER{Decision}
    A3_D_OTHER -->|Yes or Wanted to| A3_Q_PERSPECTIVE
    A3_D_OTHER -->|Still me/Not sure| A3_Q_ZOOM

    A3_Q_PERSPECTIVE[/"Q: What shifted when you imagined their view?\n[Less certain/More patient/Saw new way to help/Already had it]"\n🏷️ signal: axis3:altrocentric]
    A3_Q_ZOOM[/"Q: What would they say about your impact on them?\n[Helped them/Present but focused on me/Invisible/Added to load]"\n🏷️ signal: axis3:selfcentric]

    A3_Q_PERSPECTIVE --> A3_D_FINAL
    A3_Q_ZOOM --> A3_D_FINAL

    A3_D_FINAL{Route on\naxis3.dominant}
    A3_D_FINAL -->|altrocentric| A3_R_ALTROCENTRIC[📌 Reflection: You zoomed out. That's rare.]
    A3_D_FINAL -->|selfcentric| A3_R_SELFCENTRIC[📌 Reflection: Narrow frames are exhausting. Who did you not fully see today?]

    A3_R_ALTROCENTRIC --> SUMMARY
    A3_R_SELFCENTRIC --> SUMMARY

    SUMMARY([SUMMARY\nInterpolates axis dominants + earlier answers]) --> END([END\nSee you tomorrow.])

    %% Styling
    classDef question fill:#dbeafe,stroke:#3b82f6,color:#1e3a5f
    classDef decision fill:#fef9c3,stroke:#eab308,color:#713f12
    classDef reflection fill:#dcfce7,stroke:#22c55e,color:#14532d
    classDef bridge fill:#f3e8ff,stroke:#a855f7,color:#3b0764
    classDef terminal fill:#f1f5f9,stroke:#64748b,color:#1e293b

    class A1_OPEN,A1_Q_AGENCY_HIGH,A1_Q_AGENCY_LOW,A1_Q_CHOICE,A1_Q_CREDIT,A1_Q_STUCK question
    class A2_OPEN,A2_Q_CONTRIBUTION,A2_Q_ENTITLEMENT,A2_Q_DISCRETIONARY,A2_Q_FAIRNESS question
    class A3_OPEN,A3_Q_SELF,A3_Q_OTHER,A3_Q_PERSPECTIVE,A3_Q_ZOOM question
    class A1_D_OPEN,A1_D_AGENCY_HIGH,A1_D_AGENCY_LOW,A1_D_FINAL decision
    class A2_D_OPEN,A2_D_ENTITLEMENT,A2_D_FINAL decision
    class A3_D_OPEN,A3_D_SELF,A3_D_OTHER,A3_D_FINAL decision
    class A1_R_INTERNAL,A1_R_EXTERNAL,A2_R_CONTRIBUTION,A2_R_ENTITLEMENT,A3_R_ALTROCENTRIC,A3_R_SELFCENTRIC reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class START,SUMMARY,END terminal
```
