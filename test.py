from tasks import convert_pdf

result = convert_pdf.delay("/data/in/a.pdf", "/data/out/a.pdf")
print(result.id)
print(result.status)
print(result.get(timeout=60))

