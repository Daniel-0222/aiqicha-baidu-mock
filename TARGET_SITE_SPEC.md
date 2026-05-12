# Target Site Specification: aiqicha.baidu.com

## Overview
爱企查 (AiQiCha) is Baidu's enterprise information search platform, providing comprehensive business registration data, legal records, intellectual property, and risk information for Chinese companies.

## Key Pages

### 1. Homepage (`/`)
- Large centered search bar with placeholder "请输入企业名称、人名、产品等关键字"
- Navigation tabs: 查企业 / 查老板 / 查关系
- Hot search/trending keywords below search bar
- Category links (industry categories)
- Baidu branding with 爱企查 logo

### 2. Search Results (`/s?q=xxx`)
- Search bar at top
- Filter sidebar: region, industry, registration capital, establishment date, company status
- Result cards showing: company name, legal representative, registered capital, establishment date, status, address, business scope summary
- Pagination at bottom
- Total results count

### 3. Company Detail (`/company/<pid>`)
- Company header: name, status badge, score/rating
- Tab navigation:
  - 工商信息 (Business Registration)
  - 股东信息 (Shareholders)
  - 主要人员 (Key Personnel)
  - 对外投资 (External Investments)
  - 变更记录 (Change Records)
  - 知识产权 (Intellectual Property / Patents)
  - 经营风险 (Business Risks)
  - 司法风险 (Legal Risks)
  - 经营状况 (Business Status)

### 4. Boss/Person Search (`/s?q=xxx&t=person`)
- Search by person name
- Result cards showing person name, associated companies, roles

### 5. Relationship Graph (`/relation`)
- Visual network graph showing company-person-company relationships
- Interactive nodes

## Visual Style
- Primary color: Baidu blue (#2B6CB0 / #3385FF)
- White background with light gray cards
- Clean, data-dense layout
- Chinese-first UI with professional aesthetic
- Card-based result display
- Blue header/navigation bar
