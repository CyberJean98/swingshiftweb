<?php
/**
 * Title: Header
 * Slug: swingshift/header
 * Description: Logo, menu and the book-a-call button on midnight.
 * Categories: swingshift
 * Inserter: no
 */
?>
<!-- wp:group {"className":"ssw-wrap ssw-header-bar","layout":{"type":"default"}} -->
<div class="wp-block-group ssw-wrap ssw-header-bar"><!-- wp:image {"sizeSlug":"full","linkDestination":"custom","className":"ssw-logo"} -->
<figure class="wp-block-image size-full ssw-logo"><a href="<?php echo esc_url( home_url( '/' ) ); ?>"><img src="<?php echo esc_url( get_theme_file_uri( 'assets/brand/logo-dark-compact.svg' ) ); ?>" alt="Swing Shift Web, home"/></a></figure>
<!-- /wp:image --><!-- wp:navigation {"overlayMenu":"mobile","overlayBackgroundColor":"midnight","overlayTextColor":"sleeve","className":"ssw-nav","layout":{"type":"flex","justifyContent":"right"}} -->
<!-- wp:navigation-link {"label":"Services and prices","url":"<?php echo esc_url( home_url( '/#services' ) ); ?>","kind":"custom","isTopLevelLink":true} /-->
<!-- wp:navigation-link {"label":"Sample sites","url":"<?php echo esc_url( home_url( '/#work' ) ); ?>","kind":"custom","isTopLevelLink":true} /-->
<!-- wp:navigation-link {"label":"How it works","url":"<?php echo esc_url( home_url( '/#steps' ) ); ?>","kind":"custom","isTopLevelLink":true} /-->
<!-- wp:navigation-link {"label":"About","url":"<?php echo esc_url( home_url( '/#about' ) ); ?>","kind":"custom","isTopLevelLink":true} /-->
<!-- /wp:navigation --><!-- wp:buttons {"className":"ssw-header-cta"} -->
<div class="wp-block-buttons ssw-header-cta"><!-- wp:button -->
<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="https://calendar.app.google/3RpfjjBWRSd9tBPr6">Book a free call</a></div>
<!-- /wp:button --></div>
<!-- /wp:buttons --></div>
<!-- /wp:group -->
