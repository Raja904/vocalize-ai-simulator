# Loom Walkthrough Script

## 1. Opening Problem Statement

"This project addresses the challenge of manually calling high-intent leads for the NIAT AI Bootcamp. The current process depends on CBAs, which creates limited capacity, inconsistent follow-up, and slower response times."

## 2. Proposed Solution

"I designed an AI voice calling workflow that automatically contacts leads, has a structured conversation about the bootcamp, answers common questions, captures the outcome, and drives the lead toward registration."

## 3. Architecture Overview

"The system has five main layers: lead intake, AI voice calling, conversation intelligence, decision logic, and outcome tracking. In production, this could be connected with a voice agent platform, an LLM, and a Google Sheets-style tracker."

## 4. Conversation Flow

"The call starts with a brief introduction, then qualification, then the pitch, then objection handling, and finally a clear call to action. The agent stays natural, short, and focused on moving the student to the next step."

## 5. Decision Logic

"If the lead is interested, the system sends the registration link. If they are unsure, it schedules a callback. If they are not interested or unreachable, the outcome is logged for future analysis and prioritization."

## 6. Tracking and Analytics

"Every call outcome is recorded in a structured sheet so the team can see how many leads were tapped, how many calls connected, how many showed interest, and how many converted to registrations."

## 7. Why This Helps

"This reduces manual effort, improves speed and consistency, and creates visibility into the funnel so the team can optimize conversion over time."

## 8. Assumptions

"For this assessment, I treated the solution as a simulated prototype and architecture demo rather than a fully deployed telephony integration. The focus is on the workflow, logic, and business impact."

