//! Installs OpenIDEA-managed tools into `<local-data>/tools` with OpenIDEA's own installer
//! (`ide_tools::Tools::install`), so the offline bundle has exactly the layout, launchers
//! and `.openidea-tool.json` manifests the IDE writes itself on the target OS.
//!
//! Copied into `crates/ide-tools/examples/` of an OpenIDEA checkout by the bundle workflow:
//!   cargo run --release -p ide-tools --example prefetch -- <local-data-dir> <tool>...

use ide_core::CancellationToken;
use ide_tools::{InstallEvent, Tools};
use std::path::PathBuf;
use std::process::ExitCode;

fn main() -> ExitCode {
    let mut args = std::env::args().skip(1);
    let Some(dir) = args.next().map(PathBuf::from) else {
        eprintln!("usage: prefetch <local-data-dir> <tool>...");
        return ExitCode::from(2);
    };
    let tools = Tools::new(&dir);
    let cancel = CancellationToken::new();
    let mut failed = Vec::new();
    for name in args {
        println!("==> {name}");
        let emit = |e: InstallEvent| match e {
            InstallEvent::Line { text } => println!("    {text}"),
            InstallEvent::Progress { .. } => {}
        };
        match tools.install(&name, &[], &cancel, &emit) {
            Ok(info) => println!("    ok: {:?} {:?}", info.status, info.path),
            Err(e) => {
                eprintln!("    FAILED {name}: {}", e.message);
                failed.push(name);
            }
        }
    }
    if failed.is_empty() {
        ExitCode::SUCCESS
    } else {
        eprintln!("failed: {}", failed.join(", "));
        ExitCode::FAILURE
    }
}
