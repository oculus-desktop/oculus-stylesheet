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

    meson.add_install_script (install_exec,
        variant_target.full_path(),
        dest_theme_dir / 'gtk-4.0' / 'gtk.css'
    )

    meson.add_install_script (install_exec,
        variant_dark_target.full_path(),
        dest_theme_dir / 'gtk-4.0' / 'gtk-dark.css'
    )

    install_subdir([
        'assets',
    ], install_dir: dest_theme_dir / 'gtk-4.0' )
endforeach

# Stained Glass: the same variant with _glass.scss over it, under the theme name <variant>-glass
foreach variant : variants
    dest_theme_dir = get_option('datadir') / 'themes' / meson.project_name() + '.' + variant + '-glass'

    foreach shade : [ '', '-dark' ]
        glass_source = configure_file(
            input : 'glass.scss.in',
            output : variant + '-glass' + shade + '.scss',
            configuration : {
                'SOURCE_DIR' : meson.current_source_dir(),
                'VARIANT' : variant + shade
            }
        )

        glass_target = custom_target(
            meson.project_name() + '.' + variant + '-glass' + shade,
            input : glass_source,
            output : variant + '-glass' + shade + '.css',
            command : sass_command,
            depend_files : files('_glass.scss'),
            build_by_default: true
        )

        meson.add_install_script (install_exec,
            glass_target.full_path(),
            dest_theme_dir / 'gtk-4.0' / 'gtk' + shade + '.css'
        )
    endforeach

    install_subdir([
        'assets',
    ], install_dir: dest_theme_dir / 'gtk-4.0' )
endforeach

# Tokyo: the same variant built with Tokyo's palette and square corners, under the theme name <variant>-tokyo
foreach variant : variants
    dest_theme_dir = get_option('datadir') / 'themes' / meson.project_name() + '.' + variant + '-tokyo'

    foreach shade : [ '', '-dark' ]
        tokyo_source = configure_file(
            input : 'tokyo.scss.in',
            output : variant + '-tokyo' + shade + '.scss',
            configuration : {
                'SOURCE_DIR' : meson.current_source_dir(),
                'VARIANT' : variant + shade,
                'ACCENT' : variant
            }
        )

        tokyo_target = custom_target(
            meson.project_name() + '.' + variant + '-tokyo' + shade,
            input : tokyo_source,
            output : variant + '-tokyo' + shade + '.css',
            command : sass_command,
            depend_files : files('_tokyo.scss', '_index.scss'),
            build_by_default: true
        )

        meson.add_install_script (install_exec,
            tokyo_target.full_path(),
            dest_theme_dir / 'gtk-4.0' / 'gtk' + shade + '.css'
        )
    endforeach

    install_subdir([
        'assets',
    ], install_dir: dest_theme_dir / 'gtk-4.0' )
endforeach
