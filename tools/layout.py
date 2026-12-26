logo='<svg aria-hidden="true" viewBox="0 0 38 32"><path fill="#b84f20" d="M3 19a16 16 0 0 1 32 0"/><path d="M0 23h38M5 27h28M12 31h14" stroke="#153332" stroke-width="2"/></svg>'
sky="""<svg class="sky" viewBox="0 0 440 310" role="img" aria-label="An amber sun over a family of mathematical curves">
<defs><clipPath id="sky-window"><rect x="8" y="5" width="424" height="293" rx="7"/></clipPath></defs>
<g clip-path="url(#sky-window)"><g stroke="#dbd9cd" stroke-width=".8">"""
for i in range(15):
    sky += f'<path d="M{10+30*i} 5v295M8 {7+i*30}h424"/>'
sky+='</g><circle cx="286" cy="123" r="95" fill="#f3ac4e"/><circle cx="286" cy="123" r="110" stroke="#b75620" stroke-dasharray="2 6" fill="none"/>'
for i in range(19):
    sky+=f'<path d="M-2 {180+5*i} C126 {4+i*12} 186 {257-i*4} 299 {153+5*i} S445 {123+7*i} 460 {109+8*i} V315H-2Z" fill="#f8f6ef" stroke="#146358" stroke-width="1.45"/>'
sky+='</g></svg>'
