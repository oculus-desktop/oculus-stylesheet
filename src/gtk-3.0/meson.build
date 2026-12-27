variants = [
    'banana',
    'blueberry',
    'bubblegum',
    'cocoa',
    'grape',
    'latte',
    'lime',
    'mint',
    'orange',
    'slate',
    'strawberry',
]

sass_command = [
    sass,
    '@INPUT@',
    '@OUTPUT@'
]

foreach variant : variants
    variant_project_name = meson.project_name() + '.' + variant

    variant_target = custom_target(
        variant_project_name,
        input : 'variants' / variant + '.scss',
        output : variant + '.css',
        command : sass_command,
        build_by_default: true
    )

    variant_dark_target = custom_target(
        variant_project_name + '-dark',
        input : 'variants' / variant + '-dark.scss',
        output : variant + '-dark.css',
        command : sass_command,
        build_by_default: true
    )

    dest_theme_dir = get_option('datadir') / 'themes' / variant_project_name

    # GTK 3 apps look the same in Stained Glass and Tokyo, which need their files under their theme names too
    foreach theme_dir : [ dest_theme_dir, dest_theme_dir + '-glass', dest_theme_dir + '-tokyo' ]
        meson.add_install_script (install_exec,
            variant_target.full_path(),
            theme_dir / 'gtk-3.0' / 'gtk.css'
        )

        meson.add_install_script (install_exec,
            variant_dark_target.full_path(),
            theme_dir / 'gtk-3.0' / 'gtk-dark.css'
        )

        install_data(
            ['plank' / 'dock.theme', 'plank' / 'dock-dark.theme'],
            install_dir: theme_dir,
            rename: ['plank' / 'dock.theme', 'plank-dark' / 'dock.theme']
        )

        install_subdir([
            'assets',
        ], install_dir: theme_dir / 'gtk-3.0' )
    endforeach
endforeach
