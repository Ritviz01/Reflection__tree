```mermaid
flowchart TD
    START([🌙 START\nGood evening...]) --> A1_OPEN

    %% ─── AXIS 1: LOCUS ───────────────────────────────────────
    subgraph AX1 ["AXIS 1 — Locus: Victim ↔ Victor"]
        A1_OPEN["❓ A1_OPEN\nWeather report for today?"]
        A1_D1_HIGH{{"⚙ Decision\nHIGH path"}}
        A1_D1_LOW{{"⚙ Decision\nLOW path"}}
        A1_Q2_HIGH["❓ A1_Q2_HIGH\nWhat made it go well?"]
        A1_Q2_LOW["❓ A1_Q2_LOW\nFirst instinct when wrong?"]
        A1_R_INTERNAL["💬 Reflection\nYou tracked your own hand..."]
        A1_R_INTERNAL_SOFT["💬 Reflection\nThings went well + you showed up..."]
        A1_R_EXTERNAL["💬 Reflection\nTough day pulls outward..."]
    end

    A1_OPEN -->|"Clear/Partly cloudy"| A1_D1_HIGH
    A1_OPEN -->|"Stormy/Foggy"| A1_D1_LOW
    A1_D1_HIGH --> A1_Q2_HIGH
    A1_D1_LOW --> A1_Q2_LOW
    A1_Q2_HIGH -->|"Prepared/Adapted"| A1_R_INTERNAL
    A1_Q2_HIGH -->|"Team/Luck"| A1_R_INTERNAL_SOFT
    A1_Q2_LOW -->|"Found control"| A1_R_INTERNAL
    A1_Q2_LOW -->|"Frustrated/Waited/Looked"| A1_R_EXTERNAL

    %% ─── BRIDGE 1→2 ──────────────────────────────────────────
    BRIDGE_1_2(["🔗 BRIDGE 1→2\nShift: how handled → what gave"])
    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_INTERNAL_SOFT --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2

    %% ─── AXIS 2: ORIENTATION ─────────────────────────────────
    subgraph AX2 ["AXIS 2 — Orientation: Entitlement ↔ Contribution"]
        A2_OPEN["❓ A2_OPEN\nWhat were you tracking in interactions?"]
        A2_Q2_CONTRIBUTION["❓ A2_Q2_CONT\nGave something without being asked?"]
        A2_Q2_ENTITLEMENT["❓ A2_Q2_ENT\nWhat did you do with that feeling?"]
        A2_R_CONTRIBUTION_STRONG["💬 Reflection\nYou gave something unrequired..."]
        A2_R_CONTRIBUTION_MILD["💬 Reflection\nYou did your work, but notice..."]
        A2_R_ENTITLEMENT["💬 Reflection\nGap between give and get..."]
    end

    BRIDGE_1_2 --> A2_OPEN
    A2_OPEN -->|"Putting in"| A2_Q2_CONTRIBUTION
    A2_OPEN -->|"Getting back/Fair/Others"| A2_Q2_ENTITLEMENT
    A2_Q2_CONTRIBUTION -->|"Helped/Flagged"| A2_R_CONTRIBUTION_STRONG
    A2_Q2_CONTRIBUTION -->|"Extra within/Lane"| A2_R_CONTRIBUTION_MILD
    A2_Q2_ENTITLEMENT -->|"Affected/Frustrated"| A2_R_ENTITLEMENT
    A2_Q2_ENTITLEMENT -->|"Asked/Redirected"| A2_R_CONTRIBUTION_MILD

    %% ─── BRIDGE 2→3 ──────────────────────────────────────────
    BRIDGE_2_3(["🔗 BRIDGE 2→3\nShift: giving → who was in your frame"])
    A2_R_CONTRIBUTION_STRONG --> BRIDGE_2_3
    A2_R_CONTRIBUTION_MILD --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3

    %% ─── AXIS 3: RADIUS ──────────────────────────────────────
    subgraph AX3 ["AXIS 3 — Radius: Self-Centric ↔ Altrocentric"]
        A3_OPEN["❓ A3_OPEN\nWho was in today's biggest moment?"]
        A3_Q2_SELF["❓ A3_Q2_SELF\nNotice someone else struggling?"]
        A3_Q2_DYAD["❓ A3_Q2_DYAD\nTheir situation → you, or you → them?"]
        A3_Q2_WIDE["❓ A3_Q2_WIDE\nPrimary concern for team/wider?"]
        A3_R_ALTROCENTRIC["💬 Reflection\nFrame stretched past yourself..."]
        A3_R_SELF["💬 Reflection\nFrame was close today..."]
    end

    BRIDGE_2_3 --> A3_OPEN
    A3_OPEN -->|"Mostly me"| A3_Q2_SELF
    A3_OPEN -->|"Me + one other"| A3_Q2_DYAD
    A3_OPEN -->|"Team/Wider"| A3_Q2_WIDE
    A3_Q2_SELF -->|"Yes — stepped in"| A3_R_ALTROCENTRIC
    A3_Q2_SELF -->|"Busy/Unsure/Heads down"| A3_R_SELF
    A3_Q2_DYAD -->|"Both/Them/Independent"| A3_R_ALTROCENTRIC
    A3_Q2_DYAD -->|"Affected me"| A3_R_SELF
    A3_Q2_WIDE -->|"Team needs/Customer/People"| A3_R_ALTROCENTRIC
    A3_Q2_WIDE -->|"My work/goals"| A3_R_SELF

    %% ─── FINAL DECISION + SUMMARY ────────────────────────────
    A3_D_FINAL{{"⚙ Final Decision\naxis1 dominant?"}}
    SUMMARY_VICTOR["📋 SUMMARY — Victor Path\nOwnership + contribution + radius"]
    SUMMARY_VICTIM["📋 SUMMARY — Victim Path\nExternal + reactive + narrow"]
    END(["👋 END\nSee you tomorrow."])

    A3_R_ALTROCENTRIC --> A3_D_FINAL
    A3_R_SELF --> A3_D_FINAL
    A3_D_FINAL -->|"internal ≥ external"| SUMMARY_VICTOR
    A3_D_FINAL -->|"external > internal"| SUMMARY_VICTIM
    SUMMARY_VICTOR --> END
    SUMMARY_VICTIM --> END

    %% ─── Styling ─────────────────────────────────────────────
    classDef question fill:#1e3a5f,stroke:#4a90d9,color:#fff,rx:6
    classDef reflection fill:#1a4731,stroke:#52b788,color:#fff,rx:6
    classDef decision fill:#4a3728,stroke:#c9a96e,color:#fff
    classDef bridge fill:#2d2d2d,stroke:#888,color:#ccc,rx:20
    classDef summary fill:#3b1f4e,stroke:#9b59b6,color:#fff,rx:6
    classDef terminal fill:#111,stroke:#555,color:#aaa,rx:30

    class A1_OPEN,A1_Q2_HIGH,A1_Q2_LOW,A2_OPEN,A2_Q2_CONTRIBUTION,A2_Q2_ENTITLEMENT,A3_OPEN,A3_Q2_SELF,A3_Q2_DYAD,A3_Q2_WIDE question
    class A1_R_INTERNAL,A1_R_INTERNAL_SOFT,A1_R_EXTERNAL,A2_R_CONTRIBUTION_STRONG,A2_R_CONTRIBUTION_MILD,A2_R_ENTITLEMENT,A3_R_ALTROCENTRIC,A3_R_SELF reflection
    class A1_D1_HIGH,A1_D1_LOW,A3_D_FINAL decision
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class SUMMARY_VICTOR,SUMMARY_VICTIM summary
    class START,END terminal
```
