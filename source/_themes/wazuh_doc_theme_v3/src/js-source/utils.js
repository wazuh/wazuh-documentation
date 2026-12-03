/* -----------------------------------------------------------------------------
  Code to be used in any page
----------------------------------------------------------------------------- */

if ( typeof(versions) === 'undefined' ) {
  const versions = [];
}

/* Menu dropdown hover =========================================================== */
(function($) {
  let menuDropdowns = [];
  $('.navbar-nav .dropdown-toggle').each(function(){
    menuDropdowns.push(new bootstrap.Dropdown(this, {}));
  });
  if(window.matchMedia("(hover: hover)").matches) {
    $('.navbar-nav .dropdown-toggle').on('mouseenter', function(e) {
      if (!$(this).closest('.dropdown').hasClass('show')) {
        e.stopPropagation();
        let index = $('.navbar-nav .dropdown-toggle').index($(this));
        menuDropdowns[index].show();
      }
    });
    $('.navbar-nav .dropdown-toggle').on('mouseleave', function(e) {
      let toElement = e.toElement || e.relatedTarget;
      if ($(this).hasClass('show')
        && toElement !== $(this).siblings()[0]) {
        e.stopPropagation();
        let index = $('.navbar-nav .dropdown-toggle').index($(this));
        $(this).trigger('blur');
        menuDropdowns[index].hide();
      }
    });
    $('.navbar-nav .dropdown-menu').on('mouseleave', function(e) {
      let toElement = e.toElement || e.relatedTarget;
      if ($(this).hasClass('show')
        && toElement !== $(this).siblings()[0]) {
        let index = $('.navbar-nav .dropdown-toggle').index($(this).siblings('.dropdown-toggle'));
        $(this).siblings('.dropdown-toggle').trigger('blur');
        menuDropdowns[index].hide();
      }
    });
  }
})(jQuery);


/* Footer hover =========================================================== */
(function($) {
  if(window.matchMedia("(hover: hover)").matches) {
    $('#toggle-full-footer').on('mouseenter', function(e) {
      if (!$('.website-links').hasClass('show')) {
        e.stopPropagation();
        $('#toggle-full-footer').trigger('click');
      }
    });
    $('#toggle-full-footer-wrapper').on('mouseleave', function(e) {
      let toElement = e.toElement || e.relatedTarget;
      if ($('.website-links').hasClass('show')
        && toElement !== $(this).siblings()[0]) {
        e.stopPropagation();
        $('#toggle-full-footer').trigger('click');
      }
    });
  }
})(jQuery);

/* Desktop top-nav (gray header) ============================================================== */

/* Desktop search bar elements */
let searchbar = $('.nav-top .desktop-search-form .header-search');
let mainmenu = $('.nav-top .main-menu');
let querystr = $('.desktop-search-form .header-search .form-control');
let nav = $('.nav-top nav');

/* Avoid searching when input field is empty or contains only the placeholder text */
$('.desktop-search-form .header-search form').on('submit', function(e){
  if (querystr.val() === '' || querystr.val() === 'Search') {
    e.preventDefault();
  }
});

$('.desktop-search-form .header-search .form-control').on('focus', function(e){  /* Search button clicked */

  if (!searchbar.hasClass('expanded')) {
      /* Hide top navigation */
      $('.nav-top nav:not(.no-hide)').addClass('d-none');

        /* Change icon */
      $('.desktop-search-form .header-search svg').addClass('d-none');
      $('.desktop-search-form .header-search button[type="submit"]').attr('tabindex', '-1');
      $('.desktop-search-form .header-search .btn-close').removeClass('d-none');

      /* Expand search bar */
      searchbar.addClass('expanded').removeClass('collapsed');
      mainmenu.addClass('collapsed').removeClass('expanded');

      /* Allow autocomplete when animation finish */
      setTimeout(() => {
        $(this).attr('autocomplete', 'on');
      }, 500);

    }

});

$('.desktop-search-form .header-search .btn-close').on('click', function(e){  /* Search bar close button clicked */
    $('.desktop-search-form .header-search .btn-close').addClass('d-none');
    $('.desktop-search-form .header-search svg').removeClass('d-none');
    $('.desktop-search-form .header-search button[type="submit"]').removeAttr('tabindex');
    searchbar.removeClass('expanded').addClass('collapsed');
    mainmenu.removeClass('collapsed').addClass('expanded');
    nav.removeClass('d-none');
    querystr.val('');
    $('.desktop-search-form .header-search .form-control').attr('autocomplete', 'off');  
});

checkScroll();

/* Share the height of the version notice, which grows when its text wraps, so
   the scroll offset of the headings can clear it */
const versionNotice = document.querySelector('.no-latest-notice-wrapper');
if (versionNotice) {
  new ResizeObserver(function() {
    document.documentElement.style.setProperty('--no-latest-notice-height', versionNotice.offsetHeight + 'px');
  }).observe(versionNotice);
}

/* Hide top nav when scroll */
$(window).on('scroll', function(){
  checkScroll();
});

function checkScroll() {
  if($(document).scrollTop() > 60) {
    $('.nav-top').addClass('d-none');
    $('.inner-body').addClass('not-top');
    // $('header').addClass('shadow');
  } else {
    $('.nav-top').removeClass('d-none');
    $('.inner-body').removeClass('not-top');
    // $('header').removeClass('shadow');
  }
}

/* Using ReDoc ============================================================== */
const minVersionRedoc = '4.0';
const useApiRedoc = (compareVersion(DOCUMENTATION_OPTIONS.VERSION, minVersionRedoc) >= 0);
/* List of nodes in the toctree and the content that should be open in a new tab */
const newTabNodes = [
  'user-manual/api/reference',
  'cloud-service/apis/reference',
  'user-manual/indexer-api/reference',
];

/* Open external links in a new tab ========================================= */

let oursHost = ['documentation.wazuh.com'];

$('a.reference.external').each(function() {
  let link = new URL(this.href);
  if ( !oursHost.includes(link.host) ) {
    $(this).attr('target', '_blank').attr('rel', 'noreferrer noopener');
  }
});

/* Helpful functions ======================================================== */

/**
 * Compare the numbers of 2 release versions
 * @param {string} version1 First version to compare
 * @param {string} version2 Second version to compare
 * @return {int} Resulting value:
 *  * 1 if version1 > version2
 *  * 0 if version1 = version2
 *  * -1 if version1 < version2
 *  * false if the comparation could not be done
 */
function compareVersion(version1, version2) {
  let result = false;
  if ( typeof(version1) == 'string' && typeof(version2) == 'string') {
    let v1 = version1.split('.');
    let v2 = version2.split('.');
    if ( v1.length >= 2 && v2.length >= 2 ) {
      v1 = v1.map((x) =>parseInt(x));
      v2 = v2.map((x) =>parseInt(x));
      if ( v1[0] > v2[0] ) {
        result = 1;
      } else if ( v1[0] < v2[0] ) {
        result = -1;
      } else {
        if ( v1[1] > v2[1] ) {
          result = 1;
        } else if ( v1[1] < v2[1] ) {
          result = -1;
        } else {
          result = 0;
        }
      }
    }
  }
  return result;
}

/**
  * Marks with a give class all nodes in a list.
  * Function mainly used to mark the empty nodes (documents that contain only a toctree, without real content).
  * Note: this might be improved in the future using a new builder or extension.
  * @param {array} nodeList List of nodes that needs to be marked with the class.
  * @param {string} className Class to be applied to the nodes.
  * @param {string} fromNodeSelector Selector of the element from which the marking must be done.
  *                                  Empty string to mark all matching nodes in the whole DOM.
  */
function markTocNodesWithClass(nodeList, className, fromNodeSelector) {
  nodeList.forEach(function(tocNode) {
    markedNode = '.+\/' + tocNode + '.html';
    const regex = new RegExp(markedNode, 'g');
    $(fromNodeSelector+' a').each(function() {
      const href = $(this).prop('href').split('#')[0];
      if (regex.test(href)) {
        $(this).addClass(className);
      }
    });
  });
}
