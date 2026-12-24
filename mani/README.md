# OpenIDEA — bản của Mani (Spring Boot + Angular, Windows x64)

Nhánh `mani` = bản ổn định mới nhất của [l0ng-ai/openidea](https://github.com/l0ng-ai/openidea) + các bản sửa + gói cài offline.
Nhánh `main` giữ y nguyên bản gốc. Phiên bản đang dùng: [`versions.env`](versions.env).

## Cài trên máy công ty (không cần githubusercontent, không cần công cụ build)

1. Tải <https://github.com/danghung0503/openidea/archive/refs/heads/bundle.zip>, giải nén.
2. Thoát OpenIDEA. Chạy `openidea\OpenIDEA_<phiên bản>_x64-mani-setup.exe` (không ký số: *More info › Run anyway*).
   Đang dùng bản MSI thì gỡ trước.
3. Bấm đúp `install.cmd`: chép language server, trỏ OpenIDEA tới java-analyzer bản vá, có backup `settings.toml`.
4. **Settings › Plugins › ⚙ › Install Plugin from Package File…** › chọn theme trong `plugins\`, rồi đổi ở **Appearance › Theme**.

Máy cần có sẵn JDK và Node.js. **Đừng bấm "Update" trong OpenIDEA**: nó tải bản gốc, làm mất bản sửa.

## Các bản sửa

| Lỗi | Nằm ở |
|---|---|
| Ctrl+hover chỉ gạch chân một phần key `${t24.api-key}` | commit trên nhánh này (`src/editor/lsp/configurationNavigation.ts`) |
| `@Value` ở module thư viện không tới được `application.yml` của module app | `patches/java-analyzer/visible-resources-dependents.patch` |
| Ctrl+click key trong `application.yml` không về `@Value` / `getProperty` | `patches/java-analyzer/config-key-goto-value.patch` |
| Ctrl+click `${key}` trong yml / properties không tới nơi khai báo (cùng file, profile khác, module khác) | `patches/java-analyzer/config-placeholder-goto.patch` |
| Key yml không quay về `@Scheduled`, `@KafkaListener`… và key qua hằng số; field `@ConfigurationProperties` không tới yml | `patches/java-analyzer/yml-java-uses.patch` |
| Không diễn giải biểu thức cron của Spring (`@Scheduled`, `CronTrigger`, giá trị trong yml / properties); ít gợi ý tên tham số hơn IntelliJ | `patches/java-analyzer/zz-inlay-hints.patch` + commit trên nhánh này (`crates/ide-lsp`) |
| `${key}` trong yml / properties bị tô như chữ thường | commit trên nhánh này (`src/editor/core/cm/placeholders.ts`) |

java-analyzer là repo riêng của nhà phát hành nên giữ ở dạng patch.

## Lên bản mới (trên Mac)

```bash
mani/scripts/update.sh                 # merge bản ổn định mới nhất, thử lại các patch
git push origin mani
mani/scripts/build-mac.sh --publish    # build exe trên Mac, đưa lên Release, ghép lại nhánh bundle
```

Bản gốc đã tự sửa lỗi nào thì xoá bản sửa tương ứng. Tag phải là `mani-*`: tag `v*` sẽ chạy quy trình phát hành của bản gốc.
