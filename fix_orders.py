import re

html_file = 'user-dashboard.html'
with open(html_file, 'r') as f:
    html = f.read()

def replacer(match):
    # This will extract the order-card-top section and reformat it
    content = match.group(0)
    
    # Extract pieces using regex
    img_stack = re.search(r'(<div class="order-product-stack[^>]*>.*?</div>| <img src="[^"]*"[^>]*width="40"[^>]*>)', content, re.DOTALL)
    if not img_stack:
         img_stack = re.search(r'<img src="[^"]*"[^>]*width="round[^>]*>', content, re.DOTALL) # Fallback

    if img_stack:
         stack_html = img_stack.group(0)
         stack_html = stack_html.replace('width="40"', 'width="48"').replace('height="40"', 'height="48"').replace('me-1', 'flex-shrink-0')
         if '<img' in stack_html and not 'order-product-stack' in stack_html:
             stack_html = '<div class="order-product-stack flex-shrink-0">\n' + stack_html + '\n                                            </div>'
    else:
         stack_html = '<!-- Img Stack --!>'
         
    order_id = re.search(r'>#ECO-\d+<', content).group(0)[1:-1]
    status_pill = re.search(r'<span class="order-status-pill[^>]*>.*?</span>', content, re.DOTALL).group(0)
    title = re.search(r'<div class="fw-semibold text-dark text-truncate"[^>]*>(.*?)</div>', content, re.DOTALL).group(1).strip()
    source = re.search(r'Source:.*?Ali Trader', content, re.DOTALL).group(0).replace('\n', ' ').replace('                                                        ', ' ')
    meta = re.search(r'<div class="text-secondary" style="font-size:0.78rem;">(.*?)</div>', content, re.DOTALL).group(1).strip()
    time_icon = re.search(r'<i class="bi bi-[^"]* me-1"></i>[^<]*', content).group(0)
    price = re.search(r'৳ [\d,]+', content).group(0)

    return f'''<div class="order-card-top p-3 pb-2 d-flex align-items-start gap-3">
                                            {stack_html}
                                            <div class="flex-grow-1 min-w-0 d-flex flex-column">
                                                <div class="d-flex justify-content-between align-items-start w-100 pb-1">
                                                    <div class="d-flex align-items-center gap-2 mb-1">
                                                        <span class="fw-bold text-dark" style="font-size:0.95rem;">{order_id}</span>
                                                        {status_pill}
                                                    </div>
                                                    <div class="text-secondary" style="font-size:0.75rem;">{time_icon}</div>
                                                </div>
                                                <div class="fw-semibold text-dark mb-1" style="font-size:0.92rem;">{title}</div>
                                                <div class="mb-2" style="font-size:0.8rem; color: #43637e;">{source}</div>
                                                <div class="d-flex justify-content-between align-items-end mt-1">
                                                    <div style="font-size:0.8rem; color: #43637e;">
                                                        {meta}
                                                    </div>
                                                    <div class="fw-bold text-dark" style="font-size:1.15rem; letter-spacing:-0.02em;">
                                                        {price}
                                                    </div>
                                                </div>
                                            </div>
                                        </div>'''

new_html = re.sub(r'<div class="order-card-top">.*?</div>\s+</div>\s+</div>\s+</div', lambda m: 'FAKE', html, flags=re.DOTALL) # wait, the end tag is complex.

# Instead I will just replace order-card-top block
new_html = re.sub(r'<div class="order-card-top">.*?</div>\s+</div>\s+</div>\s+</div>\s+</div>\s+</div>', replacer, html, flags=re.DOTALL)
# That's too complex. 
