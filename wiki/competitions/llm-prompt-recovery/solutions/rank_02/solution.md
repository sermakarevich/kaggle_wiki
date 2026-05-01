# Silver Solution [Prompt Engineering]

- **Author:** Ahmet Erdem
- **Date:** 2024-04-17T07:33:01.777Z
- **Topic ID:** 494432
- **URL:** https://www.kaggle.com/competitions/llm-prompt-recovery/discussion/494432
---

I didnt finetune models and wanted to see how far I can go with prompt engineering. I also didnt try to hack the t5-base model. Here is my solution:

Using gemma-7b-it-quant, I prompt:

```
<start_of_turn>user
    1) """{original}"""
    
    2) """{rewritten}"""
    
    First text has been transformed to the second text. Explain the style changes in the second text in at most 6 words.
<end_of_turn>
<start_of_turn>model\nWords: rewritten, improved,
```

And I get something like:
> rhyme, verse, chorus, and original

I wrap it with public best mean prompt:
> Please improve this text using the writing style of  rhyme, verse, chorus, and original with maintaining the original meaning but altering the tone. Make it fun.

Using 4bit Mistral 7b-instruct-v0.1-hf, I prompt:

```python
response_start = 'Ignoring the contents and considering the style differences between the two texts, I guess this was the prompt: '

    prompt = f'''
    1) """{row.original_text}"""
    
    2) """{row.rewritten_text}"""
    
    User has the first text and wrote a prompt to the system. System generated the second text.
    What was the user's prompt? The prompt was at most 8 words and describes the transformation from the 1st text to the 2nd.
    
    Examples:
    Convert this into a sea shanty
    Rephrase this letter to infuse it with an elfin charm
    '''
    
    messages = [
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": response_start}
    ]
```

And I run this 5 times with sampling=True, topk=10, temperature=0.65 to get 5 different prompts like this:
1. 'Rewrite this text with a clever prompt'
2. 'Rewrite this text to sound like a pirates shanty'
3. 'Rewrite as a sea shanty'
4. 'Turn this into a sea shanty'
5. 'Turn this text into a shanty'

I pick the prompt which has the highest total t5-base similarity to the others. Then my final prompt looks like:
> Turn this text into a shanty. Please improve this text using the writing style of  rhyme, verse, chorus, and original with maintaining the original meaning but altering the tone. Make it fun.