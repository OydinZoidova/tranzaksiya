FROM ubuntu:latest
LABEL authors="Asia Electronics"

ENTRYPOINT ["top", "-b"]
# 1. Asos: Python 3.14 ning yengil "slim" versiyasi
FROM python:3.14-slim

# 2. uv ni rasmiy image'dan ko'chirib olamiz (pip orqali o'rnatishdan tez)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# 3. Konteyner ichidagi ish papkasini belgilaymiz
WORKDIR /app

# 4. AVVAL faqat bog'liqlik ro'yxatini ko'chiramiz (kesh uchun — pastga qarang)
COPY pyproject.toml uv.lock ./

# 5. Kutubxonalarni aynan lock bo'yicha o'rnatamiz
RUN uv sync --frozen --no-dev

# 6. Endi qolgan loyiha fayllarini ko'chiramiz
COPY . .

# 7. Konteyner qaysi portда tinglashini bildiramiz
EXPOSE 8000

# 8. Serverni ishga tushirish — dev-server emas, gunicorn
CMD ["uv", "run", "gunicorn", "--bind", "0.0.0.0:8000", "app:app"]