def analyze_answer(question, answer):
    score = 0
    feedback = []

    # Check answer length
    words = answer.strip().split()
    word_count = len(words)

    if word_count < 10:
        feedback.append("❌ Answer too short! Add more details.")
    elif word_count < 30:
        score += 20
        feedback.append("⚠️ Answer is brief. Try to elaborate more.")
    elif word_count < 80:
        score += 40
        feedback.append("✅ Good answer length!")
    else:
        score += 50
        feedback.append("✅ Excellent detailed answer!")

    # Check for filler words
    filler_words = ["umm", "uh", "like", "you know", "basically", "literally", "actually", "so yeah"]
    filler_found = []
    answer_lower = answer.lower()
    for filler in filler_words:
        if filler in answer_lower:
            filler_found.append(filler)

    if filler_found:
        feedback.append(f"⚠️ Avoid filler words: {', '.join(filler_found)}")
    else:
        score += 10
        feedback.append("✅ No filler words detected!")

    # Check for keywords in answer
    good_keywords = ["because", "therefore", "example", "for instance",
                    "experience", "project", "result", "achieved",
                    "learned", "improved", "team", "solution"]
    keywords_found = []
    for keyword in good_keywords:
        if keyword in answer_lower:
            keywords_found.append(keyword)

    if len(keywords_found) >= 3:
        score += 30
        feedback.append(f"✅ Good use of keywords: {', '.join(keywords_found[:3])}")
    elif len(keywords_found) >= 1:
        score += 15
        feedback.append(f"⚠️ Try using more specific examples and results.")
    else:
        feedback.append("❌ Add specific examples, results and experiences.")

    # Check sentence structure
    sentences = answer.split(".")
    sentence_count = len([s for s in sentences if len(s.strip()) > 5])

    if sentence_count >= 3:
        score += 10
        feedback.append("✅ Good sentence structure!")
    else:
        feedback.append("⚠️ Use multiple sentences to structure your answer.")

    # Cap score
    score = min(score, 100)

    # Overall feedback
    if score >= 80:
        overall = "🌟 Excellent answer! You are well prepared."
    elif score >= 60:
        overall = "✅ Good answer! Minor improvements needed."
    elif score >= 40:
        overall = "⚠️ Average answer. Practice more."
    else:
        overall = "❌ Needs improvement. Study and practice more."

    return score, feedback, overall


def get_tips():
    return [
        "📌 Use the STAR method: Situation, Task, Action, Result",
        "📌 Keep answers between 1-2 minutes long",
        "📌 Give specific examples from your experience",
        "📌 Avoid starting sentences with 'umm' or 'uh'",
        "📌 Speak clearly and confidently",
        "📌 Use technical terms relevant to the role",
        "📌 End with a positive conclusion"
    ]