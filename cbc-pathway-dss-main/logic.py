def get_recommendation(math, science, humanities):
    """
    Core Logic: Decides the CBC Pathway based on subject performance.
    """
    # Rule 1: STEM (Science, Technology, Engineering, Mathematics)
    # Usually requires high performance in Math and Integrated Science
    if math >= 60 and science >= 60:
        return {
            "pathway": "STEM",
            "justification": "Strong performance in Mathematics and Science meets KICD STEM requirements."
        }
    
    # Rule 2: Social Sciences (Business & Humanities)
    # Focuses on language and social studies aptitude
    elif humanities >= 60:
        return {
            "pathway": "Business & Humanities",
            "justification": "High aptitude in Social and Religious studies suggests this pathway."
        }
    
    # Rule 3: Technical & Vocational
    # Default for practical skill-based career tracks
    else:
        return {
            "pathway": "Technical & Vocational",
            "justification": "Recommended for practical-oriented learning and specialized trades."
        }