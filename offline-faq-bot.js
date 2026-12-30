const area = document.querySelector('section')
const key = 'faq'
function mount(){
  const money = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' })
  if (key === 'faq') {
    const bot = area
    function reply() {
      const text = bot.querySelector('input').value
      const answers = [
        [/return|refund|exchange/i, 'Unused items may be returned within 30 days. Source — Returns 1.'],
        [/delivery|shipping|ship/i, 'Standard delivery takes 3–5 business days. Source — Shipping 2.'],
        [/help|support|contact/i, 'The support team is available on weekdays. Source — Contact 3.'],
      ]
      bot.querySelector('output').textContent = answers.find(([pattern]) => pattern.test(text))?.[1]
        || 'I couldn’t find that in the sample policy. Please ask support.'
    }
    reply()
    bot.querySelector('button').addEventListener('click', reply)
    bot.querySelector('input').addEventListener('keydown', e => { if (e.key === 'Enter') reply() })


    return
  }
}
mount()
