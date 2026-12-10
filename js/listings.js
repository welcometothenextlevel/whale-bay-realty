/*
  WHALE BAY REALTY LISTINGS
  -------------------------
  This is the only file to edit when a listing is added, changed or sold.

  To add a listing: copy one { ... } block, paste it after the last one
  (with a comma between blocks) and fill in the details.
  To remove a listing: delete its whole { ... } block.
  The first listing in the list is the one featured on the home page.

  Fields
    id           short unique name, letters and dashes only (used in links: listings.html#id)
    status       "For sale", "Under contract" or "Sold"
    address      street address, e.g. "12 Example Street"
    suburb       e.g. "Urangan"
    price        text exactly as it should appear, e.g. "Offers over $650,000"
    beds, baths, cars   numbers or text
    land         optional, e.g. "607 m²" (leave "" to hide)
    type         e.g. "House"
    description  one or more paragraphs; separate paragraphs with a blank line
    features     optional list of short highlights
    photos       paths to photos inside the img folder; the first photo is the main one.
                 Landscape 4:3 JPG photos about 1400 x 1050 px work best.
    alt          a short description of the property for screen readers and Google
*/
window.LISTINGS = [
  {
    id: "listing-1",
    status: "For sale",
    address: "[LISTING ADDRESS]",
    suburb: "Hervey Bay",
    price: "[PRICE]",
    beds: "[BEDS]",
    baths: "[BATHS]",
    cars: "[CARS]",
    land: "",
    type: "",
    description: "[DESCRIPTION]",
    features: [],
    photos: [
      "img/listing-1/photo-1.jpg",
      "img/listing-1/photo-2.jpg",
      "img/listing-1/photo-3.jpg",
      "img/listing-1/photo-4.jpg",
      "img/listing-1/photo-5.jpg",
      "img/listing-1/photo-6.jpg"
    ],
    alt: "Coastal home for sale in Hervey Bay"
  }
];
