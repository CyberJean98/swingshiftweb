<?php
/**
 * Swing Shift Web theme setup.
 *
 * @package Swing Shift Web
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function swingshift_assets() {
	$version = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'swingshift-style', get_stylesheet_uri(), array(), $version );
	wp_enqueue_script( 'swingshift-script', get_theme_file_uri( 'assets/js/swingshift.js' ), array(), $version, array( 'in_footer' => true, 'strategy' => 'defer' ) );
}
add_action( 'wp_enqueue_scripts', 'swingshift_assets' );

function swingshift_setup() {
	add_editor_style( 'style.css' );
	remove_theme_support( 'core-block-patterns' );
}
add_action( 'after_setup_theme', 'swingshift_setup' );

function swingshift_pattern_categories() {
	register_block_pattern_category( 'swingshift', array( 'label' => __( 'Swing Shift Web', 'swingshift' ) ) );
}
add_action( 'init', 'swingshift_pattern_categories' );

/* No requests to outside servers for visitors: drop the emoji script, which can load images from s.w.org. */
function swingshift_no_emoji() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'admin_print_scripts', 'print_emoji_detection_script' );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'admin_print_styles', 'print_emoji_styles' );
	add_filter( 'emoji_svg_url', '__return_false' );
}
add_action( 'init', 'swingshift_no_emoji' );

/* Brand icons until a Site Icon is set in Settings. */
function swingshift_icons() {
	if ( has_site_icon() ) {
		return;
	}
	printf( '<link rel="icon" href="%s" type="image/svg+xml">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/favicon.svg' ) ) );
	printf( '<link rel="icon" href="%s" sizes="32x32">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/favicon-32.png' ) ) );
	printf( '<link rel="apple-touch-icon" href="%s">' . "\n", esc_url( get_theme_file_uri( 'assets/brand/apple-touch-icon.png' ) ) );
}
add_action( 'wp_head', 'swingshift_icons' );

function swingshift_theme_color() {
	echo '<meta name="theme-color" content="#1b2333">' . "\n";
}
add_action( 'wp_head', 'swingshift_theme_color' );

/* Preload the two fonts the first screen uses. */
function swingshift_preload_fonts() {
	foreach ( array( 'instrument-serif-400.woff2', 'schibsted-grotesk-variable.woff2' ) as $font ) {
		printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( get_theme_file_uri( 'assets/fonts/' . $font ) ) );
	}
}
add_action( 'wp_head', 'swingshift_preload_fonts', 1 );

/* One studio, no blog: author pages (and their feeds) would only reveal login names. Send them home. */
function swingshift_no_author_pages() {
	if ( is_author() ) {
		wp_safe_redirect( home_url( '/' ), 301 );
		exit;
	}
}
add_action( 'template_redirect', 'swingshift_no_author_pages' );
