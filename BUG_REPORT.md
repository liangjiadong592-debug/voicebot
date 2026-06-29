# AI Receptionist Bug Report

The following issues were observed while testing the AI receptionist through multiple phone calls.

---

## Bug 1 – Previous Call Context Carried Into a New Conversation

**What happened**

After completing one phone call with the patient "Jessica", I started a completely new phone call. Before I introduced myself or provided any information, the receptionist immediately assumed I was Jessica.

**Why it's a problem**

Each new phone call should begin with a fresh conversation state. Carrying over information from a previous caller could lead to patient identification errors and creates an unrealistic experience.

---

## Bug 2 – Duplicate Phone Number Verification

**What happened**

During one call, I provided my phone number when the receptionist requested it. Later in the same conversation, after my identity had already been confirmed, the receptionist asked me to provide or verify the same phone number again.

**Why it's a problem**

Repeating identity verification after it has already been completed makes the conversation longer than necessary and feels unnatural for a real medical office.

---

## Bug 3 – Premature Turn-Taking

**What happened**

In several conversations, the receptionist started responding after a brief pause even though the caller had not completely finished speaking.

**Why it's a problem**

This interruption occasionally caused overlapping speech and made the conversation feel less natural.

---

## Bug 4 – Conversation Flow Before Appointment Confirmation

**What happened**

During one scheduling call, the conversation briefly moved toward ending before all appointment details had been fully confirmed.

**Why it's a problem**

The conversation should only transition to closing after the appointment details have been completely confirmed to avoid confusion.

---

Overall, the AI receptionist handled most conversations successfully and was generally able to complete the intended tasks. The issues above were identified during real-world testing and mainly relate to conversation state management, turn-taking, and natural dialogue flow.