"""
爱企查 (AiQiCha) Mock Site - Baidu Enterprise Information Search Platform
"""
import json
import os
import copy
from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# Load data
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def load_json(filename):
    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Global data store (resettable)
_original_companies = None
_original_persons = None
companies_db = []
persons_db = []

def init_data():
    global _original_companies, _original_persons, companies_db, persons_db
    companies_db = load_json('companies.json')
    persons_db = load_json('persons.json')
    if _original_companies is None:
        _original_companies = copy.deepcopy(companies_db)
        _original_persons = copy.deepcopy(persons_db)

def reset_data():
    global companies_db, persons_db
    companies_db = copy.deepcopy(_original_companies)
    persons_db = copy.deepcopy(_original_persons)

# Initialize on import
init_data()

# --- CONSTANTS ---
INDUSTRIES = [
    "科学研究和技术服务业", "信息传输、软件和信息技术服务业",
    "批发和零售业", "制造业", "建筑业", "房地产业",
    "金融业", "交通运输、仓储和邮政业", "住宿和餐饮业",
    "教育", "卫生和社会工作", "文化、体育和娱乐业",
    "农、林、牧、渔业", "电力、热力、燃气及水生产和供应业"
]

REGIONS = [
    "北京", "上海", "广东", "深圳", "浙江", "江苏",
    "山东", "四川", "湖北", "福建", "天津", "重庆",
    "河南", "湖南", "安徽", "河北", "陕西", "辽宁"
]

CAPITAL_RANGES = [
    {"label": "100万以下", "min": 0, "max": 100},
    {"label": "100-500万", "min": 100, "max": 500},
    {"label": "500-1000万", "min": 500, "max": 1000},
    {"label": "1000-5000万", "min": 1000, "max": 5000},
    {"label": "5000万以上", "min": 5000, "max": 999999999}
]

STATUS_OPTIONS = ["存续", "在业", "注销", "吊销"]

HOT_SEARCHES = [
    "百度", "腾讯", "阿里巴巴", "华为", "字节跳动",
    "京东", "美团", "小米", "网易", "拼多多"
]


# --- SEARCH HELPERS ---
def search_companies(query, filters=None):
    """Search companies by query with optional filters."""
    if not query:
        return companies_db[:20]

    results = []
    query_lower = query.lower()

    for c in companies_db:
        # Match by name, legal_rep, business_scope
        name_match = query_lower in c.get('name', '').lower()
        scope_match = query_lower in c.get('business_scope', '').lower()
        rep_match = query_lower in c.get('legal_representative', '').lower()
        if name_match or scope_match or rep_match:
            results.append(c)

    # Apply filters
    if filters:
        if filters.get('region'):
            results = [r for r in results if filters['region'] in r.get('region', '')]
        if filters.get('industry'):
            results = [r for r in results if filters['industry'] in r.get('industry', '')]
        if filters.get('status'):
            results = [r for r in results if r.get('status') == filters['status']]
        if filters.get('capital_min') is not None:
            results = [r for r in results if r.get('registered_capital_num', 0) >= filters['capital_min']]
        if filters.get('capital_max') is not None:
            results = [r for r in results if r.get('registered_capital_num', 0) <= filters['capital_max']]

    return results


def search_persons(query):
    """Search persons by name."""
    if not query:
        return persons_db[:20]
    query_lower = query.lower()
    return [p for p in persons_db if query_lower in p.get('name', '').lower()]


def get_company_by_pid(pid):
    """Get company by pid."""
    for c in companies_db:
        if c.get('pid') == pid:
            return c
    return None


# --- ROUTES ---

@app.route('/')
def index():
    """Homepage with search bar and hot searches."""
    return render_template('index.html',
                         hot_searches=HOT_SEARCHES,
                         industries=INDUSTRIES)


@app.route('/s')
def search():
    """Search results page."""
    query = request.args.get('q', '')
    search_type = request.args.get('t', 'company')  # company or person
    page = int(request.args.get('p', 1))
    per_page = 10

    # Filters
    filters = {}
    region = request.args.get('region', '')
    industry = request.args.get('industry', '')
    status = request.args.get('status', '')
    capital = request.args.get('capital', '')

    if region:
        filters['region'] = region
    if industry:
        filters['industry'] = industry
    if status:
        filters['status'] = status
    if capital:
        for cr in CAPITAL_RANGES:
            if cr['label'] == capital:
                filters['capital_min'] = cr['min']
                filters['capital_max'] = cr['max']
                break

    if search_type == 'person':
        all_results = search_persons(query)
    else:
        all_results = search_companies(query, filters)

    total = len(all_results)
    total_pages = (total + per_page - 1) // per_page
    start = (page - 1) * per_page
    results = all_results[start:start + per_page]

    return render_template('search.html',
                         query=query,
                         search_type=search_type,
                         results=results,
                         total=total,
                         page=page,
                         total_pages=total_pages,
                         per_page=per_page,
                         filters=filters,
                         regions=REGIONS,
                         industries=INDUSTRIES,
                         capital_ranges=CAPITAL_RANGES,
                         status_options=STATUS_OPTIONS,
                         current_region=region,
                         current_industry=industry,
                         current_status=status,
                         current_capital=capital)


@app.route('/company/<pid>')
def company_detail(pid):
    """Company detail page."""
    company = get_company_by_pid(pid)
    if not company:
        # Auto-create fallback for unknown PIDs
        company = {
            "pid": pid,
            "name": f"企业{pid}有限公司",
            "legal_representative": "张某",
            "registered_capital": "1000万人民币",
            "registered_capital_num": 1000,
            "establishment_date": "2015-03-15",
            "status": "存续",
            "region": "北京",
            "industry": "科学研究和技术服务业",
            "address": "北京市海淀区中关村大街1号",
            "business_scope": "技术开发；技术咨询；技术服务；技术转让",
            "unified_social_credit_code": f"91110000{pid}X",
            "company_type": "有限责任公司",
            "shareholders": [],
            "key_personnel": [],
            "investments": [],
            "change_records": [],
            "patents": [],
            "trademarks": [],
            "business_risks": [],
            "legal_risks": []
        }

    tab = request.args.get('tab', 'basic')

    return render_template('company.html',
                         company=company,
                         tab=tab)


@app.route('/suggest')
def suggest():
    """Search suggestions API."""
    query = request.args.get('q', '')
    if not query:
        return jsonify([])

    suggestions = []
    query_lower = query.lower()
    for c in companies_db[:100]:
        if query_lower in c.get('name', '').lower():
            suggestions.append({
                'name': c['name'],
                'pid': c['pid']
            })
        if len(suggestions) >= 8:
            break
    return jsonify(suggestions)


# --- ENV SUPPORT ROUTES (Hidden) ---

@app.route('/env/reset', methods=['POST', 'GET'])
def env_reset():
    """Reset database to original state."""
    reset_data()
    return jsonify({"status": "ok", "message": "Data reset to original state"})


@app.route('/env/seed', methods=['POST', 'GET'])
def env_seed():
    """Re-seed data (reload from files)."""
    init_data()
    return jsonify({"status": "ok", "message": "Data re-seeded from files"})


@app.route('/env/state', methods=['GET'])
def env_state():
    """Get current state snapshot."""
    return jsonify({
        "status": "ok",
        "companies_count": len(companies_db),
        "persons_count": len(persons_db),
        "sample_company": companies_db[0] if companies_db else None
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
