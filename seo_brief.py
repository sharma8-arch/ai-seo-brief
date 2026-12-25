def seo_brief(topic, audience):
    return f"""Act as an SEO Strategist. Create a brief for '{topic}' (Audience: {audience}).
Include: 1. Title (<60 chars) 2. 5 Keywords 3. 3 H2 Headings 4. LinkedIn Hook."""

print(seo_brief("AI Prompting Tips", "College Students"))
